# Snapnotch

Static site for Snapnotch, the Mac app that lives in the notch.

Open it from the repo root:

```
python3 -m http.server 8765
```

Then visit `http://127.0.0.1:8765/`. The pages are plain HTML, CSS and one script. `build_site.py` rewrites them from the same footer, header and blog posts. It also writes `sitemap.xml`, `robots.txt` and `llms.txt`. `llms.txt` is a fact sheet for answer engines. `robots.txt` allows every path and points at that file.

The live site is [https://snapnotch.app](https://snapnotch.app). `.htaccess` sends `trynotchy.app`, `www.trynotchy.app` and `www.snapnotch.app` to `https://snapnotch.app` with the same path, from either `http://` or `https://`. Plain `http://snapnotch.app` goes to `https://snapnotch.app`. Canonicals use `https://snapnotch.app` with no www.
