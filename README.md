# Notchy-web

Static site for Notchy, the Mac app that lives in the notch.

Open it from the repo root:

```
python3 -m http.server 8765
```

Then visit `http://127.0.0.1:8765/`. The pages are plain HTML, CSS and one script. `build_site.py` rewrites them from the same footer, header and blog posts. It also writes `sitemap.xml` and `robots.txt`.

The live site is [https://www.trynotchy.app](https://www.trynotchy.app), on Hostinger. This repo has no redirect rules. In hPanel, add a 301 from the bare host to `https://www.trynotchy.app` and keep the path, so `https://trynotchy.app/blog/what-is-notchy/` lands on `https://www.trynotchy.app/blog/what-is-notchy/`. Both hosts currently return 200 for the same files. Canonicals already use the www host.
