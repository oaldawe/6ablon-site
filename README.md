# 6ablon.app

GitHub Pages serves the repository root on the production branch. This proposal belongs on a draft branch only. It has no deployment workflow. The support and recall site is a separate project.

## Local review

Open `index.html` or `en/index.html`. Run these commands with Python 3.10 or later.

```sh
python3 -B build.py
python3 -B checks/test_site.py
git diff -- .well-known CNAME
```

Edit the shared landing template in `build.py` and the theme in `assets/web.css`. The generator renders both landing pages, the error page and discovery files. Keep the existing platform associations unchanged. The 24 gallery assets use the approved iPhone and Android store captures of 14 December, numbered 0–5 for each language and platform. Both the platform picker and FAQ work without scripts. The Readex Pro license accompanies the local fonts.

The bilingual legal pages are editable HTML sources. The English anchor is `#english`. Keep both language sections aligned with the support site. Review the proposed data wording, earlier-version disclosures, retention details, effective dates and draft indexing flags before any release. Keep the email exclusion comments so Cloudflare does not inject a decoder on pages with scripts disabled.

The [edge proposals](ops/README.md) are inactive review files. Building this project cannot activate them.
