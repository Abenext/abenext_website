# Abenext — Website design handoff for Claude

This package is a design and implementation brief for the existing Abenext website. It is not a request to start a new website, invent services or change the company's business strategy.

## Copy this instruction to Claude

> Read this entire handoff, starting with BRAND_GUIDELINES.md, MOTION_SPEC.md and design-tokens.css. Inspect the three primary visual references and the original logo. Apply the light, sophisticated brand system to the existing website, using the existing project and your established knowledge of Abenext as the source of truth for company content. The website should be highly animated, product-led, distinctive and polished, with an orchestrated hero, scroll-driven storytelling, interactive product demonstrations and excellent micro-interactions. Do not use a dark-first theme. Do not add or promote standalone app development (including web/mobile or custom app development) or vendor-specific ERP migration offerings. ERP implementation is our focus; any data transition work is determined by the client's actual requirements. Preserve working features, routes, existing business logic and SEO. Do not copy unsupported services, statistics, names, contact details or altered logos from the illustrative images. Implement the design rather than merely proposing it. Test the result at desktop and mobile widths, including reduced motion, keyboard access and performance. Report changes, tests and any unresolved issues.

## Reading order and authority

1. This file and the owner's latest corrections: authoritative scope.
2. `BRAND_GUIDELINES.md`: master visual, accessibility, page and engineering rules.
3. `MOTION_SPEC.md`: required advanced motion direction, storyboard, implementation and acceptance tests.
4. `design-tokens.css`: reference token definitions; adapt to the current framework.
5. `assets/logo/abenext-original.png`: original artwork, authoritative; use as-is.
6. `references/primary/`: latest approved-direction visual inspiration (not pixel-perfect production specifications).
7. `references/secondary/`: complementary layout, photography and application ideas.
8. `references/concepts/`: historical comparisons and unapproved logo concepts only. Do not implement them as final assets.

The previous initial dark brand board has intentionally been omitted. The historical comparison image contains a dark example solely for comparison; it is NOT a recommended direction. The mockups contain old services and illustrative financial UI, altered logos, unverified contact details and occasional colour/text errors. Do not copy those details. Do not deploy the mockups themselves as website backgrounds or screenshot-based pages.

## Repository integration

Extract into a folder such as `docs/abenext-brand/` inside the existing repository. Keep the original asset in the project's actual public asset directory as appropriate. Use `CLAUDE_INSTRUCTIONS_SNIPPET.md` to append a small persistent instruction to the existing CLAUDE.md (do not overwrite existing project instructions). Review the current codebase before changing files; do not change the framework just for this redesign. Use the existing project facts for service and product descriptions. Where uncertain, retain verified existing information or flag the issue instead of inventing new offerings.
