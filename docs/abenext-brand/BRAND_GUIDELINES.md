# ABENEXT — Master brand and website implementation guidelines

**Direction:** Quiet Confidence / Engineered Progress  
**Tagline:** Technology for What's Next  
**Default experience:** Light, sophisticated, product-led, highly animated.

## 1. Role and scope

Act as senior brand designer, UI/UX designer, frontend architect, SEO specialist and full-stack developer. Redesign the existing Abenext website into a cohesive premium enterprise technology experience, not a generic agency template, WordPress-style card collection, or futuristic AI startup. Implement actual reusable components in the current project; this brief is not a request to invent new business offerings or replace working functionality. Inspect the existing framework, routes, components, dependencies, content, integrations, SEO and brand assets first. Preserve business logic, existing valid URLs and functionality. Use existing verified Abenext information and the project's established context as the source of truth for the company and its services.

**Owner's scope correction:** Do not advertise standalone app development, web/mobile development or custom app development as a service. Preserve actual ERPNext configuration and customization that is already part of the verified ERP offering. Do not promote migration from SAP or any other named system as a service or claim prior migration experience. Data transition, if required, is assessed as part of an individual client's ERP implementation. No dedicated migration service section, navigation item, landing page or migration SEO campaign should be introduced. If a now-out-of-scope page exists, review it and choose a relevant replacement or redirect with SEO preservation; do not blindly delete routes or remove operational backend code. These corrections override any earlier mockup text or brief. Do not change existing product names, roadmap or pricing without checking project facts.

## 2. Brand foundation and voice

Abenext is an enterprise technology partner from Pakistan serving business owners, CFOs, finance teams, IT teams and ERPNext partners. It helps businesses connect operations, improve financial workflows and move forward with reliable ERP and intelligent automation. Regional and international positioning should follow existing verified company information; do not invent local offices, customers or credentials.

Core values:
- Precision: accurate engineering, clear implementation and deliberate design.
- Progress: practical improvements to real business workflows.
- Partnership: transparency and dependable long-term support.

Personality: calm, confident, precise, human, sophisticated, technically capable. Write in active voice and sentence case. Explain specific business outcomes rather than using hype. Examples: 'Connect finance, inventory and operations' instead of 'Unlock limitless potential'; 'Open-source tools with optional paid AI plans' instead of 'Revolutionary AI'; 'Plan an ERP implementation around your business' instead of 'Guaranteed transformation'. Never invent client logos, awards, partner badges, official certifications, testimonials, numerical claims or contact details.

## 3. Creative direction

Light, spacious and elegant. Use approximately 65% white, 20% frost/neutral surfaces, 8% navy typography or elements, 4% pink accents and 3% pink-tinted surfaces. At least 80–85% of the visual experience should read as light. These are approximate visual proportions. Dark backgrounds may appear sparingly in a compact CTA or existing optional theme, never as the default hero or dominant visual language.

Use large editorial typography, negative space, grid discipline, real product visuals, subtle shadows, precise outlines, and the signature Next Path graphic. Combine strong typography with rich orchestrated motion (see MOTION_SPEC.md); sophistication comes from timing and spatial composition, not decorative noise. Avoid heavy gradients, excessive glass, neon, generic AI robots, random blobs, glowing brains, redundant pill shapes, repetitive card grids, and stock handshake imagery. Premium software sites such as Linear, Stripe, Apple and Vercel are quality references, not templates to copy.

## 4. Logo and asset rules

Use `assets/logo/abenext-original.png`, the supplied transparent 1024 × 266 PNG, unmodified, as the master. It has a distinctive pink lowercase a and n with navy lettering. Do not typeset, trace, stretch, crop, rotate, redraw or replace the artwork. Use an authentic SVG if supplied in the existing project and verified against the master. Alternative logos in `references/concepts` are unapproved; never use them in production.

For a reversed version, change only the navy elements to white, keeping the pink elements and all geometry unchanged. Use an approved reversed asset, or flag the need for one if absent. Single-colour and favicon variants must preserve the original symbol and be approved before replacement. Do not use CSS inversion to approximate colours. Proposed favicon sizes: 16/32/48px and 180px Apple touch icon. Clear space: at least one-quarter of full logo height on each side, provisional pending vector inspection. Desktop header width 160–190px; mobile 125–145px; footer 160–180px. Full logo minimum: approximately 120px without tagline, 200px with tagline when practical; test actual legibility. Use a verified no-tagline version in compact placements, rather than cropping the master. If the small tagline is illegible, request an approved compact version or give the logo more room. Preserve aspect ratio with intrinsic dimensions and object-fit: contain. Avoid busy or low-contrast backgrounds.

## 5. Palette and design tokens

Use `design-tokens.css` as the reference for centralized CSS variables or framework theme tokens. Do not scatter hardcoded colours in components.

| Name | Hex | Role |
|---|---|---|
| Next Pink | #F2115C | Fixed original brand pink, accents, motif, large headline accent |
| Midnight Navy | #000B20 | Fixed original navy, main text, selective dark elements |
| Deep Pink | #C20D49 | Accessible CTA with white label, text links, light focus |
| Dark Pink | #A90B40 | CTA hover |
| Soft Pink | #FF759F | Accent on dark surfaces |
| Pink Mist | #FDE7EF | Tinted surfaces and icon backgrounds |
| Pure White | #FFFFFF | Default page/card |
| Frost | #F5F7FA | Alternate page sections |
| Cloud | #E2E8F0 | Decorative borders and dividers |
| Steel | #526178 | Secondary light text, interactive outlines |
| Silver | #A8B5C9 | Secondary dark text and interactive outlines |
| Slate Navy | #33445F | Neutral dark design detail |
| Navy Surface | #0B1930 | Optional dark surface |
| Navy Elevated | #14243D | Optional dark card |
| Dark Border | #2B3B54 | Decorative dark border |

Do not introduce an unrelated decorative accent. Functional colours are independent of branding:

| State | Light text | Light surface | Dark text |
|---|---|---|---|
| Success | #16794B | #E7F6EE | #75D9A5 |
| Warning | #925400 | #FFF3D6 | #F5C66A |
| Error | #B42318 | #FEECEB | #FF9B94 |

Brand pink is not an error or negative-value colour. Use icons and labels in addition to colour. Optional gradients: subtle white-to-Frost or white-to-Pink Mist for light backgrounds; Deep Pink to Next Pink for decorative paths only; navy-to-Navy Elevated only for limited dark areas. No gradients behind essential text unless worst-case contrast passes.

## 6. Accessibility and contrast

Target WCAG 2.2 AA. Normal text ≥4.5:1, large text ≥3:1; essential graphical objects and interactive boundaries ≥3:1 against adjacent surfaces where applicable. Large text is at least 24 CSS px regular or about 18.67 CSS px bold. Do not round a failing contrast ratio up to a pass. The table below is calculated from the exact hex values using sRGB relative luminance, and supersedes any inconsistent numbers or colours in the earlier brief and mockups. Primary CTA is Deep Pink with white text. Original brand pink with white text fails normal text AA; navy text on brand pink passes. Use Deep Pink for small pink text on light surfaces. Decorative outlines are not suitable as the only indicator of interactive boundaries. Dark primary buttons use brand pink with navy text or soft pink on hover, not low-contrast Deep Pink against navy. Verify contrast in every state and against actual composited backgrounds.

| Text | Background | Contrast | Normal text |
|---|---|---:|---|
| #000B20 | #FFFFFF | 19.65:1 | AAA |
| #000B20 | #F5F7FA | 18.31:1 | AAA |
| #000B20 | #FDE7EF | 16.71:1 | AAA |
| #526178 | #FFFFFF | 6.29:1 | AA |
| #526178 | #F5F7FA | 5.86:1 | AA |
| #526178 | #FDE7EF | 5.35:1 | AA |
| #C20D49 | #FFFFFF | 6.09:1 | AA |
| #C20D49 | #F5F7FA | 5.68:1 | AA |
| #C20D49 | #FDE7EF | 5.18:1 | AA |
| #FFFFFF | #C20D49 | 6.09:1 | AA |
| #FFFFFF | #A90B40 | 7.48:1 | AAA |
| #FFFFFF | #F2115C | 4.19:1 | Large only |
| #FFFFFF | #000B20 | 19.65:1 | AAA |
| #FFFFFF | #0B1930 | 17.56:1 | AAA |
| #FFFFFF | #14243D | 15.56:1 | AAA |
| #000B20 | #F2115C | 4.69:1 | AA |
| #000B20 | #FF759F | 7.76:1 | AAA |
| #A8B5C9 | #000B20 | 9.47:1 | AAA |
| #A8B5C9 | #0B1930 | 8.46:1 | AAA |
| #A8B5C9 | #14243D | 7.50:1 | AAA |
| #FF759F | #000B20 | 7.76:1 | AAA |
| #FF759F | #0B1930 | 6.94:1 | AA |
| #FF759F | #14243D | 6.15:1 | AA |
| #F2115C | #000B20 | 4.69:1 | AA |
| #F2115C | #0B1930 | 4.19:1 | Large only |
| #F2115C | #14243D | 3.71:1 | Large only |
| #F2115C | #FFFFFF | 4.19:1 | Large only |
| #F2115C | #F5F7FA | 3.91:1 | Large only |
| #F2115C | #FDE7EF | 3.56:1 | Large only |
| #75D9A5 | #000B20 | 11.44:1 | AAA |
| #75D9A5 | #0B1930 | 10.22:1 | AAA |
| #75D9A5 | #14243D | 9.06:1 | AAA |
| #F5C66A | #000B20 | 12.32:1 | AAA |
| #F5C66A | #0B1930 | 11.01:1 | AAA |
| #F5C66A | #14243D | 9.76:1 | AAA |
| #FF9B94 | #000B20 | 9.70:1 | AAA |
| #FF9B94 | #0B1930 | 8.67:1 | AAA |
| #FF9B94 | #14243D | 7.68:1 | AAA |
| #16794B | #E7F6EE | 4.86:1 | AA |
| #925400 | #FFF3D6 | 5.46:1 | AA |
| #B42318 | #FEECEB | 5.76:1 | AA |

## 7. Typography

Use free Google Fonts: **Manrope** for headings (600–800), **Inter** for body, navigation, buttons and UI (400–600), **IBM Plex Mono** for technical details, code, transaction identifiers and API samples (400–500). Do not imitate the custom logo lettering. Use font-display: swap, optimized WOFF2 from a legitimate source, variable fonts where practical, and framework font optimization. No font files are bundled. Use normal sentence case except compact editorial labels. Maintain readable line lengths around 60–75 characters.

| Style | Weight | Desktop px / line-height | Mobile px / line-height |
|---|---:|---|---|
| Display | 800 | 72 / 80 | 44 / 50 |
| H1 | 700 | 56 / 64 | 36 / 44 |
| H2 | 700 | 40 / 48 | 30 / 38 |
| H3 | 700 | 28 / 36 | 24 / 32 |
| H4 | 600 | 22 / 30 | 20 / 28 |
| Lead | 400 | 20 / 32 | 18 / 28 |
| Body | 400 | 16 / 26 | 16 / 26 |
| Small | 400 | 14 / 22 | 14 / 22 |
| Caption | 500 | 12 / 18 | 12 / 18 |
| Button | 600 | 14–16 / 20–24 | 14–16 / 20–24 |
| Technical | 400 | 13 / 20 | 12 / 18 |

**Website sizes (owner, 31 Dec 2026):** the site uses smaller text than the table above. Body 15px, lead 15–16px, buttons and navigation 14px, H1 up to 42px, H2 up to 28px, H3 up to 20px, page headers up to 29.5px. Text that was already 13px or smaller stays as it is, and form fields keep 16px on phones. Match these sizes in new work.

Use clamp() where appropriate. Display tracking -0.035em, main headings -0.025em, smaller headings -0.015em, body normal. Avoid unnecessary all-caps or bold paragraphs. For future Arabic/Urdu localization, accommodate RTL and suitable script fonts (e.g. IBM Plex Sans Arabic / Noto Sans Arabic) if needed.

## 8. Signature motif: The Next Path

Derive a forward-moving, sweeping tapered path from the pink a's internal cutout in the original logo. Do not modify the logo itself. Construct reusable SVG geometry with broad curves or precise cutaway shapes, layered translucent pink and neutral paths and a single focal highlight. Use generous negative space and typically 3–12% opacity behind content. Full-strength accent is fine in a small decorative focal area away from text. Create variants for hero, section transitions, product visuals, CTA and social graphics. Motion should trace the path as a signal connecting enterprise systems, not animate the logo artwork. Avoid random decorative blobs or generic abstract ribbons unrelated to the mark.

## 9. Layout and component system

4px base spacing: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128px. Desktop max content width 1280px, 12 columns, 24px gutters, 32–48px outer padding and 96–128px section spacing. Tablet 24px outer padding and 64–80px sections. Mobile 20px padding (16px if necessary at 320px) and 56–72px sections. Use split compositions, product-led panels, asymmetric editorial sections, connected diagrams, selective cards and full-width breathing room. Avoid every section being the same three-column grid.

- Primary CTA: Deep Pink, white text, Dark Pink hover, 48–52px height, 8px radius, Inter 600, 20–28px horizontal padding. Optional arrow moves 3px. On dark use brand pink with navy text.
- Secondary CTA: transparent/white, navy text, Steel 1px outline; hover Frost. On dark use white text and Silver outline.
- Links: Deep Pink on light, Soft Pink on dark, underline where needed. 2px visible focus ring with 3px offset, contrasting against surrounding background; verify all states.
- Cards: white surface, decorative Cloud border, 12–16px radius, 24–32px padding, subtle shadow and clear hierarchy. Hover lift ≤3px, slight shadow and arrow movement. Meaningful interactive cards should have visible labels and focus, not rely on subtle borders.
- Inputs: 8px radius, 48px height, visible labels and accessible Steel outlines. Standard radius 6/8/12/16/24px; reserve 24px for large visual panels. Do not make everything pill-shaped. Touch targets at least 44 × 44px.
- Shadows: navy tinted, low opacity; use token definitions. Avoid thick shadows and glossy cards.
- Icons: Lucide or consistent existing library, 24px grid, 1.75–2px stroke, rounded endpoints. Use Deep Pink on Pink Mist, navy on light, Soft Pink on dark. ERP Layers, FBR Receipt Text, Cloud, Headset, Integration Workflow, Bank Reconciliation Landmark, Audit Shield Check, Collections Wallet, WhatsApp Message Circle and Portal Users, where applicable. Use third-party logos only legitimately.

## 10. Visuals and imagery

Product-first. Use actual ERPNext and Abenext AI interfaces where available. Build interactive HTML/SVG demos rather than relying on flat, AI-generated dashboard screenshots. Use realistic browser/device frames only when helpful, clean UI, representative ERP workflows, readable labels and clearly marked demonstration data. Never publish confidential customer information or invent features. Generated reference images are for visual direction only; do not use their altered logos, fake financial values, named people, office addresses or contact information as factual content.

Use photography selectively: natural daylight, authentic professional environments, Pakistani and Gulf business settings where appropriate, neutral grading, real teams and architectural details. Do not misrepresent illustrative images as actual staff or offices. Prefer product visuals for the main hero. Use consistent image ratios and optimized responsive WebP/AVIF; use SVG for technical line graphics.

## 11. Header and navigation

Refined sticky light header, 76–88px high, original logo left, existing verified navigation centre, consultation CTA right. Suggested categories if consistent with existing architecture: Home, Services/ERPNext, Abenext AI, Industries, Resources, About. Search only if genuinely functional. Dropdown/mega-menu should group verified services and products; remove unconfirmed app-development and named migration categories. Distinguish current AI products from upcoming products. Preserve existing valid links and URLs. Header may compact slightly on scroll, with thin border/soft shadow. Mobile menu must support expand/collapse, keyboard, Escape, focus and clear navigation. No layout shift on sticky state change.

## 12. Homepage experience (adapt to existing content)

The following is a design and layout direction, not a requirement to invent a new information architecture. Reuse existing approved copy and service content wherever appropriate. Do not create a dark full-screen hero. Do not copy old service lists from screenshots.

1. **Hero:** 'Technology for What's Next'. Suggested eyebrow: ENTERPRISE TECHNOLOGY & INTELLIGENT SOFTWARE. Suggested subline: 'Connected enterprise systems and intelligent automation built around your business.' CTA Explore Solutions; secondary Discover Abenext AI. White/Frost background, large left-aligned Manrope typography, selective pink emphasis, animated ERPNext workspace with layered product windows and a Next Path motif on the right. No fake product functionality. See MOTION_SPEC for precise choreography.
2. **Capabilities:** Compact icon strip or editorial service navigation, using only current verified offerings. ERP implementation, ERP customization, FBR integration, cloud hosting and support may be represented where already established; use existing project content for exact names and availability. No forced service count.
3. **Solutions:** 'One technology partner. Connected solutions.' Explain actual ERP services, using varied card sizes or a featured ERP panel instead of identical card rows. Each link must resolve to a real relevant page.
4. **ERPNext showcase:** 'Your entire business. One connected system.' Use an interactive tabbed product showcase with finance, sales, procurement, inventory, manufacturing, projects, HR or other modules that are actually relevant. Show real screenshots or labelled sample UI. CTA Explore ERPNext Solutions.
5. **Abenext AI:** 'Intelligence built into your ERP.' Light or soft pink surface, interactive product panels, open-source framing and verified paid plan information. See section 14.
6. **FBR e-invoicing / integrations:** 'Compliance, connected to your business.' Include only verified workflow stages and current details. Use animated data-flow diagram. Do not claim official authorization or guaranteed compliance. Integrations and data onboarding should be framed around actual ERP project requirements, not standalone vendor-specific migration offerings.
7. **Industries:** 'Built around the way your industry works.' Show only supported sectors. Use realistic illustrations or existing case studies, not invented customers.
8. **Implementation:** 'A clear path from planning to progress.' Five-step proposed timeline: Discover, Design, Build, Launch, Evolve. Adapt to actual process. Desktop scroll-linked progress, mobile vertical sequence. Data transition, where relevant, is part of the client-specific implementation rather than a marketed migration service.
9. **Why Abenext:** 'Engineering expertise. Business understanding.' Explain verified differentiators, ERP expertise, support and open-source approach; use evidence from existing project. No fabricated numbers.
10. **Insights:** 'Practical knowledge for what's next.' Real guides, articles and updates. No fake authors or dates.
11. **CTA:** 'Let's build what's next.' Contact or book consultation using a real working route or form. Premium white/pink composition or one compact navy banner.
12. **Footer:** Logo, verified company description, relevant navigation, product and resource links, verified contacts/socials/legal pages. Prefer light Frost with navy text; optional compact dark treatment only if visually justified.

## 13. Other page design

Use current page architecture and URLs as the authority. Do not add new service pages for excluded offerings. Relevant pages may include ERPNext, ERP customization, FBR integration, cloud, support, Abenext AI and its actual products, About, Industries, Resources, Contact and consultation. Only implement pages corresponding to verified content and requirements. Remove or update misleading legacy content safely, preserving routing/SEO through relevant redirects if necessary.

Service page pattern: breadcrumbs, service-specific hero, business problem, solution, key capabilities, product visual or diagram, implementation approach, relevant industries or related services, genuine FAQ and CTA. Vary compositions by service; do not duplicate copy. ERPNext example: 'One connected ERP. Complete business visibility.' FBR example: 'Simplify FBR e-invoicing with ERPNext.' Use actual modules, implemented functionality and current regulatory information; verify any claims before publication.

About page: editorial storytelling and real team information; do not imply unverified locations or years of experience. Contact page: concise split layout with working form and verified contact information. Resources: clean editorial cards, accessible filtering if relevant. All pages use the same tokens, typography and motion vocabulary, not separate themes.

## 14. Abenext AI product experience

Abenext AI is a product family under the parent identity. Use the same palette, fonts and logo. The brief identifies Bank Reconciliation, Audit Watchdog and Collections Agent as current tools, with WhatsApp Assistant and Customer & Supplier Portal as upcoming. Verify actual current availability against the project before publication; do not imply upcoming products are live. Use the existing verified licensing, open-source links, pricing, functionality and security details. Do not invent plans, model providers, guarantees or features.

Overview heading suggestion: 'Intelligent tools for the ERP you already use.' Product detail layout: product hero, problem, how it works, actual demo, capabilities, ERPNext integration, security/data handling, installation/documentation, repository, verified plan info, FAQ, CTA. Only show available actions. For demos: matching example bank transactions and ledger rows; flag illustrative audit entries for review; show an illustrative receivables and draft follow-up workflow. Clearly label sample data. Do not imply autonomous financial execution or approval unless actually supported. Demonstrations must never trigger real financial actions. Use tabbed/interactive storytelling rather than only static cards. See motion spec.

## 15. Motion requirements

The website must be **highly animated**, not a static page with generic fade-ups. Implement the choreography in MOTION_SPEC.md: animated hero, logo-derived SVG path, scroll-linked product story, animated ERP modules, AI demos, connected timeline, meaningful micro-interactions and transitions. Rich motion is a deliberate requirement, but keep reading, navigation and conversion easy. No scroll hijacking, excessive dark effects or animation-dependent content. Reduced motion, pause controls and mobile adaptation are mandatory. Use existing tools where appropriate; choose a lightweight motion architecture based on the actual project.

## 16. Forms, accessibility and responsive behaviour

Keep all working contact/consultation integrations. Use actual required fields from existing flow: name, work email, company, optional phone, country, service and project requirements as appropriate. Visible labels, server-side validation, real loading/error/success, spam protection and privacy notice. Never report success without backend confirmation. No fake endpoints or unnecessary personal fields.

Semantic landmarks, logical headings, skip link, keyboard navigation, focus management for dialogs/dropdowns, Escape behaviour, descriptive image alt, visible focus, status announcements, appropriate ARIA only when needed. Respect WCAG contrast and reduced-motion preferences. Ensure links/buttons are real semantic elements and clickable target sizes are comfortable.

Test widths 320, 375, 390, 430, 768, 1024, 1280, 1440, 1920px. No horizontal overflow, clipped text, overlapping nav, tiny screenshots, focus traps or hover-only interactions. Stack hero and cards appropriately, simplify product graphics on small screens, preserve readable labels. Adapt for touch devices and future RTL. Motion must scale down gracefully on mobile, not disappear entirely except for reduced-motion users.

## 17. SEO and content

Preserve existing indexed URLs, metadata, internal links, redirects and search rankings as far as possible. Focus on existing verified ERPNext implementation/customization, ERP support, FBR e-invoicing, cloud and AI tools where appropriate. Use Pakistan, UAE or other geographic keywords naturally only when the current company content supports them. No vendor-specific migration SEO or standalone app-development SEO. No keyword stuffing, duplicate location pages, invented reviews or ratings. Unique title and meta description, canonical, meaningful H1 and heading hierarchy, XML sitemap, appropriate robots.txt, Open Graph/social images, breadcrumbs, descriptive alt, relevant internal links and accurate structured data (Organization, Service, SoftwareApplication, BreadcrumbList, Article where applicable). Validate changes.

## 18. Performance, dark mode and architecture

Target good Core Web Vitals: LCP ≤2.5s, INP ≤200ms, CLS ≤0.1. Aim for Lighthouse >90 accessibility/best practices/SEO and strong measured performance. These are goals, not guaranteed results. Optimize responsive images, prioritize actual hero LCP, lazy load below-fold media and motion code, use efficient font loading, cache appropriately, avoid layout shifts and unnecessary libraries or scripts. Profile animation on desktop and mobile. Avoid large autoplay videos, heavy WebGL and full-screen canvas by default. See motion budgets.

Light mode is default. If dark mode exists, preserve and refine it only as secondary experience. No need to introduce dark mode solely for this redesign. Use approved reversed logo, white text, Silver secondary text and Soft Pink links against Navy surfaces; dark CTA token uses navy text on brand pink. Never copy initial dark brand board.

Centralize reusable components: Header, desktop/mobile navigation, MegaMenu, Footer, Container, Section, SectionHeading, Button, Link, Service/Product/Article/Industry cards, ProductScreenshot, ProductDemo, BrandMotif, Timeline, CTA, Breadcrumb, FAQ, ContactForm, Status/ComingSoon and SEO. Reuse existing framework patterns; avoid needless abstractions or replacing working components. Keep motion primitives separate from semantic content so content remains visible without JS.

## 19. Implementation sequence and QA

1. Inspect code and current facts, assets, styles, routes, content, integrations, SEO and performance. Identify excluded service content and plan safe cleanup without deleting working code. Inventory actual product imagery.
2. Implement design tokens, font loading, original logo, reusable components, header/footer and baseline accessibility.
3. Build/refine light homepage and its premium animation scenes, followed by ERPNext and AI experiences. Integrate real product data/illustrations where appropriate.
4. Apply shared visual and motion system to other existing pages. Refine responsive layouts and forms. Keep actual content and route functionality.
5. Test desktop/mobile, keyboard, reduced motion, low-power conditions, performance, build/lint, relevant tests, routing and lead generation. Fix issues rather than merely report them. Provide changed files, before/after screenshots when available, actual test results and unresolved assumptions.

### Verification status from previous editable brief

The owner had checked the first 14 checklist items in the prior brief: logo, light design, brand consistency, tokens, typography, CTA contrast, page consistency, polished hero, whitespace, restrained gradients/dark sections, cards, links and forms. These are recorded as prior user markings, not independently verified test results; recheck after redesign.

### Final acceptance checklist (retest all items)

- [ ] Original logo correct; no alternate unapproved logo; no dark-first hero.
- [ ] Light and sophisticated style, consistent tokens/fonts/spacing, accessible contrast and component states.
- [ ] Product-led hero, intentional animated scenes and interactive demos—not merely fade-up effects.
- [ ] No standalone app-development or vendor-specific migration claims, cards, navigation or new SEO landing pages.
- [ ] Existing verified content, current/upcoming products and genuine company details correct; no invented stats/credentials.
- [ ] All links, menus, routes and forms functional; real submission feedback; business logic preserved.
- [ ] Responsive checks at listed widths, no overflow or clipped/overlapping content.
- [ ] Keyboard, visible focus, screen reader support, contrast, reduced motion and pause/replay controls.
- [ ] Performance measured, imagery optimized, no animation-related layout shift or console errors.
- [ ] SEO, redirects, canonical, structured data, sitemap and metadata verified.
- [ ] Build, lint and relevant automated tests pass; desktop/mobile visually inspected.

Do not make destructive database changes, expose credentials, unnecessarily install dependencies or replace working functionality with mockups. Implement within existing architecture. After each implementation phase report actual changes, tests, unresolved issues and assumptions. Final standard: polished international enterprise technology website that is distinctly Abenext, rich in motion yet clear and usable.
