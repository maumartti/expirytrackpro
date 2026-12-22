# ExpiryTrackPro — website and product preview

Static, responsive English-language website for expirytrackpro.com. No npm, database, PHP or Laravel installation is needed for this version.

## Contents
- `expirytrackpro/`: complete public website. This is the directory whose **contents** belong in the Apache DocumentRoot.
- `source/content.py`: original page content and CSV template definitions.
- `source/editorial.py`: subject-specific examples, workflow headings and spreadsheet tips.
- `source/build.py`: Python 3 generator for HTML, sitemap and downloadable CSV templates. Existing CSS/JS/assets remain in the public directory.
- `SEO-PLAN.md`: page-to-keyword map and launch checklist.

## Deploy to Ubuntu / Apache2
Assuming the ZIP is already in `/var/www/`, and Apache's virtual host already uses `/var/www/expirytrackpro` as DocumentRoot:

```bash
cd /var/www
DEPLOY_DIR=$(mktemp -d /tmp/expirytrackpro-deploy.XXXXXX)
unzip expirytrackpro.zip -d "$DEPLOY_DIR"
# Optional backup of the existing website before overwriting matching files:
cp -a /var/www/expirytrackpro /var/www/expirytrackpro-backup-$(date +%Y%m%d_%H%M%S)
rsync -av "$DEPLOY_DIR/expirytrackpro/" /var/www/expirytrackpro/
# Only if required, ensure the website is readable by Apache:
chmod -R a+rX /var/www/expirytrackpro
apache2ctl configtest
curl -I https://expirytrackpro.com/
curl -I https://expirytrackpro.com/sitemap.xml
```

No `--delete` is used, so unrelated pre-existing files are preserved. If a previous Laravel installation or rewrite rule remains in the same vhost, check Apache's settings first. Archive and remove only old public files that you have confirmed are unnecessary. `.htaccess` configures index.html and a custom 404 if Apache permits those directives. HTTPS/certificates stay as already configured. Use the canonical non-www domain; if www is configured and its certificate is valid, redirect it to the canonical domain in Apache.

All internal links assume deployment at the domain root, not a subdirectory. Serve using HTTP locally (opening an individual HTML file through file:// is not supported).

```bash
python3 -m http.server 8000 --directory expirytrackpro
# open http://localhost:8000
```

## Editing and GitHub
Keep `expirytrackpro/`, `source/`, this README and SEO-PLAN.md in the repository. Deploy only `expirytrackpro/`. To regenerate HTML after changing content, run `python3 source/build.py` from the repository root. Edit editorial examples in `source/editorial.py` and CSS and JavaScript in `expirytrackpro/assets/`. No environment variables or secrets are needed. Don't commit user data or real uploaded documents.

## Preview limitations
- The interactive demo stores fictional records only in the current browser's localStorage. It does not authenticate users, store attachments, send notifications or synchronize between users.
- The two date calculators and CSV downloads run without accounts. CSV starter files open in Excel or Google Sheets but do not have formulas or macros.
- The displayed prices are proposed US dollar prices, not live offers. No payment integration.
- The contact page prepares a local draft but does not deliver it. Connect a genuine business inbox and contact backend before launch.
- About, privacy and terms are preview-stage content. Add verified operator identity, contact information, applicable data practices and have the production policies reviewed before collecting personal information or charging customers. Do not insert an invented street address or customer claims.
- The first commercial MVP should implement secure authentication, workspaces and access, a database, server-side reminder jobs, validated imports/exports, optional secured attachments and billing.

## SEO launch
Verify domain ownership in Google Search Console and submit `https://expirytrackpro.com/sitemap.xml`. Inspect the home, core product page, free tools and a few templates. Check real server responses (200 pages / 404 unknown URLs), mobile rendering, canonical domain, HTTPS, and crawlability. Avoid indexing duplicate legacy pages. Improve pages based on queries and actual search impressions, not a target number of pages. Sitemap discovery does not guarantee indexing or ranking.
