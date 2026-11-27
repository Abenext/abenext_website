
## Abenext website brand and motion

For every website page, UI component or visual change, follow `docs/abenext-brand/BRAND_GUIDELINES.md`, `docs/abenext-brand/MOTION_SPEC.md`, and `docs/abenext-brand/design-tokens.css`. Use the exact original logo from the handoff; reference images are inspiration, not authoritative text or assets. Light-first, elegant, enterprise-grade styling with deliberately rich, accessible animation is required. Use existing verified services and product content; do not introduce standalone app-development or named migration offerings. Preserve existing routes, business logic, security and SEO. Report regressions, assumptions and test results. Respect reduced motion and performance budgets. Do not replace an existing production component with a non-functional visual mockup.

### Website code map
- Base layout: `abenext_website/templates/abx_base.html` (header and footer in `templates/includes/`).
- Icons: `templates/includes/abx_icons.html`, a Lucide macro. Add new icons there.
- Styles: `public/css/abx.css`. Script: `public/js/abx.js` (vanilla JS, no libraries; the page must work without it).
- Pages: `www/home.html` (route `/`, set by `home_page = "home"` in hooks.py) and `www/contact.html`.
- Enquiry form: `api.submit_enquiry` creates or updates a Lead.
- Never invent client logos, figures, testimonials or contact details.
