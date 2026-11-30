"""Check a rendered NN0Y site without making requests to external sites."""

import argparse
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

from lxml import html

ORIGIN = "https://nn0y.com"
LEGACY_POSTS = (
    "/blog/awards/",
    "/blog/continuing/",
    "/blog/first-post/",
    "/blog/projecting/",
    "/blog/receiver-prototype/",
    "/blog/toroids/",
    "/sdr_project_log/SDR-project-phase-1-oscillator/",
    "/sdr_project_log/SDR-project-phase-2-downconversion/",
    "/sdr_project_log/new-project-phase-0/",
)
NAVIGATION = ("/posts/", "/projects/", "/shack/", "/tools/", "/about/")


def check(root, baseurl):
    errors = []
    path_for = {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}
    pages = {n: html.document_fromstring(p.read_bytes()) for n, p in path_for.items() if n.endswith(".html")}
    anchors = {n: set(p.xpath("//@id | //a/@name")) for n, p in pages.items()}

    def url_for(name):
        path = "/" + name.removesuffix("index.html") if name.endswith("/index.html") or name == "index.html" else "/" + name
        return ORIGIN + baseurl + path

    def require(condition, message):
        if not condition:
            errors.append(message)

    def link(page_name, value):
        if not value:
            return
        url = urlsplit(urljoin(url_for(page_name), value))
        if url.scheme not in {"http", "https"} or url.netloc.lower() != urlsplit(ORIGIN).netloc:
            return
        path = unquote(url.path) or "/"
        if not path.startswith(f"{baseurl}/"):
            errors.append(f"{page_name}: URL is outside the site base path: {value}")
            return
        name = path[len(baseurl) + 1:]
        if not name or name.endswith("/"):
            name += "index.html"
        elif name not in path_for and f"{name}/index.html" in path_for:
            name += "/index.html"
        if name not in path_for:
            errors.append(f"{page_name}: missing target: {value}")
        elif url.fragment and name in anchors and not url.fragment.startswith(":~:"):
            require(unquote(url.fragment) in anchors[name], f"{page_name}: missing anchor: {value}")

    for name, page in pages.items():
        for value in page.xpath("//a/@href | //img/@src | //script/@src | //link/@href"):
            link(name, value)
        for srcset in page.xpath("//img/@srcset[not(starts-with(., 'data:'))]"):
            for candidate in srcset.split(","):
                if candidate.strip():
                    link(name, candidate.split()[0])

        canonical = page.xpath('//link[@rel="canonical"]/@href')
        og_url = page.xpath('//meta[@property="og:url"]/@content')
        require(canonical == og_url == [url_for(name)], f"{name}: invalid canonical or Open Graph URL {canonical}")
        require(page.xpath('//link[@rel="alternate"][@type="application/atom+xml"]/@href')
                == [f"{baseurl}/feed.xml"], f"{name}: missing feed discovery")
        for selector in ('@property="og:image"', '@name="twitter:image"'):
            images = page.xpath(f"//meta[{selector}]/@content")
            require(len(images) == 1 and images[0].startswith(f"{ORIGIN}{baseurl}/assets/"),
                    f"{name}: missing absolute preview image ({selector})")
            for url in images:
                link(name, url)

    for path in ("/", "/page2/", "/404.html", "/categories/", "/tags/", *NAVIGATION, *LEGACY_POSTS):
        link("index.html", baseurl + path)
    home = pages.get("index.html")
    if home is not None:
        for variant in ("wide", "compact"):
            destinations = home.xpath(f'//nav[contains(@class, "nn-nav--{variant}")]//a/@href')
            require(destinations == [baseurl + path for path in NAVIGATION], f"Unexpected {variant} navigation")
        require(len(home.xpath('//div[@class="widget-container"]/div')) == 3, "Homepage station widgets missing")
    require("404.html" in pages and pages["404.html"].xpath('//meta[@name="robots"]/@content') == ["noindex"],
            "404 page should be noindex")

    for filename, field in (("feed.xml", "{http://www.w3.org/2005/Atom}id"), ("sitemap.xml", "{http://www.sitemaps.org/schemas/sitemap/0.9}loc")):
        if filename not in path_for:
            errors.append(f"Missing {filename}")
            continue
        locations = [element.text for element in ET.parse(path_for[filename]).iter(field)]
        require(bool(locations), f"{filename}: no URLs")
        for location in locations:
            require(bool(location and location.startswith(f"{ORIGIN}{baseurl}/")), f"{filename}: invalid URL {location}")
            require(not (location or "").endswith("/404.html"), f"{filename}: includes 404")
            if location != f"{ORIGIN}{baseurl}/feed.xml":
                link("index.html", location)

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} pages, {len(LEGACY_POSTS)} legacy posts, navigation, assets, anchors, and metadata.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--baseurl", default="")
    args = parser.parse_args()
    check(args.directory, args.baseurl.rstrip("/"))
