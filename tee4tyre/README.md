# Tee4Tyre — website rebuild, version 6 — recent work gallery
Original responsive design using the supplied logo, business details and existing services. Django-rendered pages, custom CSS, optional React enquiry widget and SQLite locally/MySQL on supported hosting. No external runtime CDN. Preview is static; the admin needs Django.

## Local setup (Python 3.11–3.13)
```sh
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Migration 0003 automatically creates the business settings, six services, five London coverage areas and three supplied review excerpts. It also upgrades matching V2 starter data; custom service/area edits are preserved. Existing matching V2 reviews are published in response to the requested correction. To restore missing starter entries manually, run `python manage.py seed_site` (does not overwrite existing entries).

Visit http://127.0.0.1:8000 and /admin/. Tests: `python manage.py test`; check migrations with `python manage.py makemigrations --check --dry-run`.

## React (optional)
The default form works with plain JavaScript. To enable the React version: install Node 22.12+ (or compatible newer LTS), `cd frontend`, `npm install`, `npm run build`, then set `REACT_ENABLED=1` in the Django process environment. Retain package-lock.json after the first verified install; commit it. The Vite build includes React and requires no Node server on Namecheap. The preview uses the plain JS fallback. Neither Django nor npm dependencies could be installed in the generation environment; run all build/test steps locally before staging.

## Client approvals
* WhatsApp confirmed: +44 7958 928033. New installs seed this number; migration 0002 fills it for existing matching records only if blank. All logos link directly to WhatsApp; Home remains in navigation. Postcode validates format only, then opens a prefilled WhatsApp message. No online booking, payment or stored customer enquiries. Verify on a real phone before launch.
* Approve review excerpts and their permitted use; they are now visible by default in both the preview and Django database; unpublish them in admin if permission is not confirmed before launch. Verify the Google profile link (currently a name-search link).
* London-wide coverage is based on the client brief (all 32 boroughs plus the City of London); attendance is subject to availability and safe access. Confirm prices, opening hours, real photos and legal company details. No invented ratings totals, arrival guarantees, or price claims. Original wheel illustration is a temporary visual, not a client photograph.
* Privacy page is a draft and needs a UK privacy/data handling review; add company number and registered office as legally required and consent setup before analytics or marketing cookies.
* Review the five location drafts for actual local value; avoid duplicate/doorway pages. Add actual local information before indexing them; unpublish any not ready.
* The blog starts empty; publish approved posts or remove blog navigation until ready. There is no online payment, online dispatch or stored enquiry form at present.

See DEPLOYMENT.md and SEO_CHECKLIST.md before touching production.

## Version 5 design update
The coverage graphic is self-contained CSS/HTML/SVG in `templates/coverage_map.html`, shared by the homepage and coverage overview. Its five region links use the existing area records; borough text remains in the coverage cards. There is one status pill in the homepage hero; the former decorative 24/7 graphics were removed. To regenerate the offline preview, run `python preview/build_preview.py` with Jinja2 available. See TEST_STATUS.md for remaining production checks.

## Version 6 — photo gallery
See `GALLERY_GUIDE.md` for the exact upload folder, JSON filename and preview regeneration steps. No database changes are required.
