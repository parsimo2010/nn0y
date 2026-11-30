"""Size and defer local images in a fresh Jekyll build, leaving source Markdown alone."""

import argparse
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit

from lxml import html
from PIL import Image, ImageOps

PHOTO_FORMATS = {"JPEG", "MPO", "WEBP"}
RASTER_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def optimize(root, baseurl):
    origin = "nn0y.com"

    def source(url):
        parsed = urlsplit(url)
        prefix = f"{baseurl}/assets/images/"
        if parsed.netloc.lower() not in ("", origin) or not parsed.path.startswith(prefix):
            return None
        return unquote(parsed.path[len(baseurl) + 1:])

    def output(relative, suffix):
        name = Path(relative).relative_to("assets/images")
        dest = Path("assets/generated") / name.with_name(f"{name.name}-{suffix}")
        (root / dest).parent.mkdir(parents=True, exist_ok=True)
        return root / dest, f"{baseurl}/{quote(dest.as_posix())}"

    @lru_cache(maxsize=None)
    def variants(relative):
        with Image.open(root / relative) as original:
            # Phone JPEGs may contain an auxiliary frame (MPO); use the primary photo.
            if original.format != "MPO" and getattr(original, "is_animated", False):
                return None
            image = ImageOps.exif_transpose(original)
            width, height = image.size
            mode = "RGBA" if image.has_transparency_data or image.mode == "RGBA" else "RGB"
            image = image.convert(mode)
            photo = original.format in PHOTO_FORMATS
            widths = sorted({min(width, size) for size in (480, 800, 1200)})
            paths = []
            for size in widths:
                dest, url = output(relative, f"{size}.webp")
                scaled = image.resize((size, max(1, round(height * size / width))), Image.Resampling.LANCZOS)
                scaled.save(dest, "WEBP", quality=84, lossless=not photo, method=5)
                paths.append(f"{url} {size}w")
            return width, height, ", ".join(paths)

    @lru_cache(maxsize=None)
    def social(relative):
        with Image.open(root / relative) as original:
            image = ImageOps.exif_transpose(original).convert("RGBA")
            # Keep schematics and screenshots complete, and crop only photographs.
            if original.format in PHOTO_FORMATS:
                image = ImageOps.fit(image, (1200, 630), Image.Resampling.LANCZOS)
            else:
                image.thumbnail((1200, 630), Image.Resampling.LANCZOS)
            card = Image.new("RGB", (1200, 630), "#e3f2e7")
            card.paste(image, ((1200 - image.width) // 2, (630 - image.height) // 2), image)
            dest, url = output(relative, "social.jpg")
            card.save(dest, "JPEG", quality=86, optimize=True)
            return url

    images = 0
    for path in sorted(root.rglob("*.html")):
        page = html.document_fromstring(path.read_bytes())
        for image in page.xpath("//img[@src]"):
            src = source(image.attrib["src"])
            if not src or Path(src).suffix.lower() not in RASTER_EXTENSIONS:
                continue
            if not (root / src).is_file() or "srcset" in image.attrib:
                continue
            info = variants(src)
            if info is None:
                continue
            width, height, srcset = info
            parent = image.getparent()
            role = (parent.get("class") or "").split()
            image.set("srcset", srcset)
            if "archive__item-teaser" in role:
                sizes = "(max-width: 512px) 95vw, (max-width: 1200px) 46vw, 340px"
            elif "nn-intro__figure" in role:
                sizes = "(max-width: 672px) 90vw, (max-width: 1000px) 42vw, 420px"
            elif "author__avatar" in role:
                sizes = "110px"
            else:
                sizes = "(max-width: 768px) 95vw, 800px"
            image.set("sizes", sizes)
            if "width" not in image.attrib and "height" not in image.attrib:
                image.set("width", str(width))
                image.set("height", str(height))
            if image.get("fetchpriority") != "high" and "loading" not in image.attrib:
                image.set("loading", "lazy")
            image.set("decoding", "async")
            if (Path(src).suffix.lower() in {".png", ".bmp"} and width >= 800
                    and image.xpath('ancestor::*[contains(concat(" ", normalize-space(@class), " "), " page__content ")]')
                    and not image.xpath("ancestor::a")):
                label = image.get("alt") or "image"
                full = html.Element("a", href=image.attrib["src"], attrib={
                    "class": "nn-full-image", "aria-label": f"Open full-size image: {label}"
                })
                parent.replace(image, full)
                full.tail, image.tail = image.tail, None
                full.append(image)
            images += 1

        for meta in page.xpath('//meta[@property="og:image" or @name="twitter:image"][@content]'):
            url = meta.attrib["content"]
            src = source(url)
            if src and (root / src).is_file() and Path(src).suffix.lower() in RASTER_EXTENSIONS:
                parsed = urlsplit(url)
                meta.set("content", urlunsplit((parsed.scheme, parsed.netloc, social(src), "", "")))

        path.write_bytes(html.tostring(page.getroottree(), encoding="UTF-8"))
    print(f"Optimized {images} image references ({variants.cache_info().currsize} originals, "
          f"{social.cache_info().currsize} social cards).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--baseurl", default="")
    args = parser.parse_args()
    if not (args.directory / "index.html").is_file():
        parser.error(f"No Jekyll build found in {args.directory}")
    optimize(args.directory, args.baseurl.rstrip("/"))
