# Version 3 verification
- Generated all 18 static pages and checked their internal links, contact URLs and key content counts. Homepage includes 3 supplied reviews, 6 services, and 5 London region cards plus a general enquiry card. Service and coverage listings are populated in the preview.
- Rendered the embedded homepage in Chromium at 1440, 1024, 768, 390 and 320 pixels; no horizontal overflow detected. Browser navigation to local URLs is blocked in this environment, so the multi-page link check was static, not browser navigation.
- Python syntax compilation passed. Django dependencies are unavailable in this environment (pip could not retrieve Django), so the new migration, Django test suite and optional React build have NOT been run here. Run `python manage.py migrate` and `python manage.py test` locally, verify admin and migration content, and stage before production.
- Reviews are supplied screenshots, not a live Google review feed. Confirm publication permission. Phone/WhatsApp links checked as URLs, not by placing actual calls/messages.

# Version 5 verification
- Removed both redundant hero 24/7 graphics, retaining one compact red status pill. Wording now reads “24/7 SERVICE · OPEN NOW”; this describes published business hours, not a live dispatcher or availability feed.
- Added a responsive, explicitly schematic London region diagram to the homepage and coverage overview. No remote map scripts, embedded iframe, API key, or Google imagery. Direct Google Maps and existing Google business search links are external user-initiated navigation.
- Verified 18 static pages, internal links, contact URL targets, 3 homepage reviews, 6 services, all 5 region links and the borough directory. Chromium rendering and map label bounds/non-overlap passed at 1440, 1024, 768, 390 and 320 pixels. Python syntax compilation passed. Actual Django migrations/tests and React build remain unverified in this environment.

## Version 6 (gallery)
* Tested the JSON loader with seven temporary local WebP images, a missing filename (strict validation rejects it), and a direct HTTPS URL format (not fetched).
* Rebuilt the static preview with seven entries and verified six on the homepage and seven on `/gallery/`, service links, lazy loading and descriptive alt text. All 19 pages passed internal-link and contact-link checks; three reviews, six services and London coverage remain intact.
* Chromium browser rendering with CSS and local images embedded passed at widths 320, 390, 768, 1024 and 1440px for populated homepage and gallery. Direct file navigation was blocked by the test environment, so browser checks used embedded HTML; relative file references were checked separately.
* Removed every temporary image and entry before packaging. Empty-state preview rebuilt and checked. No real photos supplied yet. No new migration needed. Python syntax compilation passed. Django/WhiteNoise are not installed in this environment; actual Django request handling, collectstatic, and Namecheap deployment remain untested. Run `python manage.py test` and check staging before launch.
