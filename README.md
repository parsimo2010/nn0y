# NN0Y hamshack online

[NN0Y.com](https://nn0y.com/) is Harris's amateur radio project log, built with Jekyll and Minimal Mistakes.

## Write and preview

- Write posts in `_posts/` and update the station page in `_pages/shack.md`. Project and resource listings live in `_pages/projects.md` and `_pages/tools.md`.
- To add an OscarSDR log to the series navigation, set its `project_series` to `OscarSDR` and give it a numeric `project_order` and a short `project_label`.
- Keep original photos and figures under `assets/images/` and use regular Markdown image syntax with descriptive alt text. An existing image can also be used as a post's `header.teaser`. No separate thumbnail or social card is needed.
- Run `bundle install` and `bundle exec jekyll serve` for a quick preview.

## Check the production build locally

With Ruby 3.3, Python 3.12, and Node.js 22 or newer:

```bash
python -m pip install -r script/requirements.txt
JEKYLL_ENV=production bundle exec jekyll build
python script/site_images.py _site
python script/check_site.py _site
node --test script/test_swr.mjs
```

The image step adds responsive WebP variants and social previews to the generated site. Original images and their URLs stay available. Run it after a fresh Jekyll build.

The pull request workflow runs the same checks without deploying. It checks internal links, anchors, images, legacy post URLs, and metadata without depending on the availability of external sites.
