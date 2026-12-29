# MULAN 沐岚 website

The published pages of https://mulanbath.com/ (GitHub Pages, branch `main`, root). Each push to `main` goes live.

- 199 pages in 17 languages: English at `/`, Chinese at `/zh/`, and `zh-tw ja ko th vi id ms hi fil es fr de pt ar ru`. The blog articles are English only.
- These files are generated. The source (text, templates, checks) is in `cheung-create/mulan-site-preview`, so make text changes there and rebuild. An edit made only here is lost at the next update.
- Keep `CNAME` (`mulanbath.com`) and `.nojekyll`.

## Update

In a clone of the source repository with its full git history:

```
SITE_BASE=https://mulanbath.com python -I build/build.py
python -I build/check_site.py dist --definition "<one-line definition from data/brand.json>"
```

Do not set `NOINDEX`. Replace everything here except `CNAME` and this file with the contents of `dist/`, commit and push. Then run `python -I build/live_audit.py https://mulanbath.com`.
