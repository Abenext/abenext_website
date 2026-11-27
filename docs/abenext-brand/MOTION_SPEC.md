# Abenext — Advanced motion and interaction specification

## 1. Intent

Highly animated, light, premium enterprise software website. The site should feel alive and thoughtfully choreographed, with the quality of a polished product-launch website. Motion is a primary part of the experience, not a few incidental fades. Use original logo-inspired paths, layered product UI, responsive scroll storytelling, interactive demos and refined transitions. Preserve the actual existing content and functionality; never invent a feature to support an animation. Maintain strong reading hierarchy and CTA visibility at all times.

Motion grammar: **Connect → Reveal → Resolve.** A signal travels along a path, related UI is revealed, and the scene resolves to a stable, readable composition. Reuse this grammar across hero, ERP, AI, implementation, and contact interactions. Keep white and frost surfaces dominant, with controlled pink movement and navy typography.

## 2. Design and implementation primitives

| Primitive | Duration / range | Easing / use |
|---|---|---|
| Button / link feedback | 140–180ms | ease-out; 3px arrow translation |
| Dropdown / tab indicator | 200–280ms | standard; transform and opacity |
| Card hover | 180–240ms | standard; 2–3px lift |
| Section reveal | 500–700ms | entrance; 12–24px rise |
| Group stagger | 60–100ms | cap group at ~700ms |
| Hero composition | 750–1200ms | entrance; layered UI |
| SVG path draw | 1000–1600ms | standard; progress signal |
| Product crossfade / shared element | 300–450ms | standard |
| Scroll-linked scene | 1–2 viewport heights | direct, lightly smoothed progress |
| Workflow demo | 6–10s per sequence | staged; pause/replay controls |
| Route transition (if appropriate) | 180–300ms | subtle fade, no navigation delay |

Standard: cubic-bezier(0.4,0,0.2,1). Entrance: cubic-bezier(0.16,1,0.3,1). Exit: cubic-bezier(0.4,0,1,1). For progress tracks use linear or very lightly smoothed interpolation. Avoid bounce, overshoot, elastic spring and aggressive zoom. Animate transform and opacity primarily. Use SVG stroke-dashoffset for small meaningful paths; profile any filter, mask or clip-path animation.

## 3. Homepage motion storyboard

### Scene A — Hero: a living ERP workspace (required)

Desktop composition: two columns, large Manrope heading on left, real or clearly labelled illustrative product workspace on right. Build the latter with layered DOM/SVG UI or optimized real screenshots plus accessible annotations. Keep hero copy and CTAs visible immediately in initial HTML; use short progressive enhancement, never block reading or clicks while motion loads.

| Time from entrance | Action |
|---|---|
| 0–150ms | Header and hero content available; soft motif already visible in final static fallback |
| 0–700ms | Headline and subline enter with gentle 12px rise and opacity; short line-level stagger, no per-letter effects |
| 120–850ms | ERP product frame resolves from 20px offset and 0.98 scale, with stable reserved dimensions |
| 250–1100ms | Next Path SVG sweeps behind workspace; 1–2 small nodes illuminate |
| 450–1200ms | Supporting finance and Abenext AI panels slide into alignment; use 8–16px offsets |
| 800–1600ms | Illustrative charts or row states resolve once to final values, if verified or clearly labelled sample data |
| After entrance | Optional one finite ambient pulse or workflow sequence; do not leave continuous distractors running without user control |

Use a subtle pointer-responsive depth effect on non-interactive decorative layers only, desktop fine pointer only, maximum 4–8px displacement or 1–2° tilt. Never tilt the actual readable interface, text or CTA. Reset smoothly on pointer exit. Avoid unnecessary GPU layers and heavy 3D engines. Disable on touch, reduced motion and low-performance conditions. On mobile keep the same design language, shorter sequence (≤900ms) with stacked text and one legible product visual.

### Scene B — Connected capabilities (required)

Use verified existing service categories. As the section enters the viewport, reveal a thin pink signal/path and stagger the icons or cards at 70–90ms. No unsupported service categories from the mockups. On hover/focus, an icon draws a short stroke or shifts 2px and the directional link becomes more prominent. Use responsive wrapping, not a perpetual carousel. A tab or link must actually navigate or change meaningful content.

### Scene C — ERPNext scroll-driven product story (required)

Create a light split section with a desktop sticky visual panel and 3–5 narrative steps, covering actual relevant ERP modules. Example conceptual steps: finance → inventory → purchasing → operations. Determine actual labels and features from the project.

As normal scroll advances, update module label, highlighted area, sample chart or screenshot and a compact progress marker. Crossfade between states in 300–450ms. A thin Next Path connector indicates relationships. Keep page scrolling native: no scroll-jacking, locked scrolling, forced snap or mandatory traversal. Reserve space for sticky content; keep header and focus visible. Provide clickable/tabbable step controls and equivalent text for keyboard/screen-reader users. Manual selection must work without requiring scroll. For mobile use normal stacked steps or accessible tabs instead of pinning a large visual. If JS fails, render all explanatory steps or first useful screenshot and accessible navigation.

### Scene D — Abenext AI interactive demonstration (required)

Use a light pink-tinted panel with a product switcher for the verified tools. Keep current/upcoming states accurate. Use actual UI where possible; otherwise label the demo 'Illustrative demo / sample data'. Do not represent a simulation as a live feature. Each product can have a 6–10 second sequence with visible Play/Pause/Replay and a readable final state. No real financial actions are executed. Prefer manual playback; an in-view preview may run once if reduced motion is off, but never force loops.

**Bank Reconciliation:** display sample bank and ledger entries; trace connector lines; highlight proposed match; show clear result / human review state. 0–2s rows enter, 2–4s compare, 4–6s match highlight, 6–8s final state. Adapt to actual functionality.

**Audit Watchdog:** sample ledger rows, one potential anomaly highlighted with functional warning colour (not brand pink), a review panel and final state. Avoid implying automatic correction or approval.

**Collections Agent:** sample receivables items, select an illustrative overdue entry, reveal a draft follow-up and human review action. Do not send a message or imply autonomous sending unless verified. Use functional error/warning colours only for appropriate statuses.

Use keyboard-operable tabs, accurate selected state and controlled announcements (do not announce every animated frame). Upcoming products display a clear static Coming soon status and verified links only. Stop demos offscreen, when switching product, when tab hidden or on manual pause. Reset on replay, not on random scroll movement. Reduced motion: static final view and manually selectable steps.

### Scene E — FBR / integration data flow (required where the section exists)

Light diagram with actual verified ERP invoice and integration stages. A small pink signal travels along SVG connector paths; functional state colours show real or illustrative outcomes. Labels remain visible throughout. Use one 3–5s finite sequence or an explicit replay button. Do not display fabricated API responses, actual confidential data, official authorizations or guaranteed regulatory outcomes. Do not show a vendor migration animation.

### Scene F — Implementation timeline (required)

Use 5 proposed stages (Discover, Design, Build, Launch, Evolve) adapted to existing verified process. Draw a thin progress line according to section intersection or scroll progress. Highlight stage markers sequentially. Each stage is readable without animation. Desktop horizontal or staggered editorial layout; mobile vertical. Keep animation synchronized to natural scroll, not forced timing. Use scroll-progress motion sparingly so this scene remains distinct from ERP product storytelling.

### Scene G — CTA / footer (required)

Final CTA: refined light or compact navy banner. Next Path resolves toward CTA with 500–900ms stroke reveal or subtle mask. No distracting perpetual movement; CTA visible and operable immediately. Footer links have crisp hover/focus transitions. A back-to-top control, if existing/appropriate, must respect reduced motion.

## 4. Inner-page motion

- Service pages: unique light hero with a diagram or verified product screenshot; animate connectors and progressively reveal key capabilities. Use the same design language, not identical hero on every page.
- Abenext AI detail pages: product demo as the hero's main visual or immediately after; tabs, step controls, pause/replay, stable readable state, actual features only.
- About: restrained image reveal and editorial section transitions. Do not imply generated people are staff.
- Contact: elegant focus, validation and submission transitions, real backend state only. Do not use an animated success state before successful submission.
- Resources: refined filter/tab underline and card reveal; preserve accessible search/filter behavior if existing.
- Navigation: active link underline; dropdown opacity/position transition; mobile menu with proper focus management and escape-to-close. Do not animate delayed navigation or hide links from keyboard.
- Route changes: optional framework-native subtle transition if it does not disrupt history, scroll restoration, focus, LCP or reduced motion; never add a fake loading overlay.

## 5. Implementation approach (choose after inspecting project)

Reuse existing animation utilities and dependencies when suitable. CSS transitions and keyframes for micro-interactions. IntersectionObserver for one-time section entrances and in-view lifecycle. For complex timelines use the project's existing motion library; if none, choose one appropriate to the actual framework (e.g. GSAP + ScrollTrigger for advanced timelines, or Motion in a compatible React project). Verify dependency versions, licensing and compatibility before installing. Do not install both libraries by default. Native CSS scroll-driven animations may be used with feature detection and an equivalent fallback. Do not force a framework migration. Avoid scroll-smoothing libraries that intercept native scrolling. Use browser-native scroll behavior and optional animation only when beneficial.

Proposed reusable primitives: Reveal, StaggerGroup, AnimatedPath, ScrollStory, ProductScene, DemoPlayback, TimelineProgress, MotionPreferences and AnimatedLink. Framework-specific names/structure may differ. Use shared duration/easing tokens from design-tokens.css. Keep semantic text and links independent of animation wrappers. Use transform-origin deliberately, local animation scope, cleanup observers/listeners/timelines on unmount, restore scroll state on navigation, and avoid duplicate animation initialization. Batch scroll/pointer updates with requestAnimationFrame if needed, use passive listeners when appropriate, and avoid per-frame component re-rendering or forced layout reads/writes. Remove temporary will-change when finished. No animation-dependent data fetching.

### Progressive enhancement pattern

```css
/* Default content stays visible if JS is unavailable. */
.ab-reveal { opacity: 1; transform: none; }
/* Apply the initial state only once the animation system has initialized. */
.ab-motion-ready .ab-reveal[data-motion-state="pending"] {
  opacity: 0;
  transform: translateY(16px);
}
.ab-motion-ready .ab-reveal[data-motion-state="visible"] {
  opacity: 1;
  transform: none;
  transition: opacity var(--duration-reveal) var(--ease-entrance),
              transform var(--duration-reveal) var(--ease-entrance);
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto !important; }
  .ab-motion-ready .ab-reveal,
  .ab-scroll-scene, .ab-animated-path {
    opacity: 1 !important;
    transform: none !important;
    animation: none !important;
    transition: none !important;
  }
}
```

This is a pattern, not drop-in implementation. Never apply hidden pending states to the primary hero text, primary CTA or LCP content; for these use visible-by-default entrance enhancement. Ensure initialization failure and focus entry reveal pending content. For SVG final states reset stroke offsets and all scene-specific masks in reduced motion. Check matchMedia in JS, respond to changes and clean up listeners. Do not indiscriminately disable functional state changes with a global animation rule; keep instant accessible state feedback.

## 6. Motion accessibility and performance budgets

- WCAG 2.2 AA: no flashing more than permitted; no rapid flashing effects at all preferred. Provide pause/stop/hide for relevant automatic moving content lasting over five seconds. Avoid distracting infinite loops. Never gate reading or interactions on animation completion.
- Reduced motion: suppress parallax, tilt, scroll-linked transforms, path drawing, number counting and auto-play. Render meaningful final state and explicit step controls. Keep layout identical in meaning. A pause setting should persist during navigation where practical.
- Native scrolling and keyboard access: no keyboard traps or pinned overlays covering focused elements. Focusable content must not be invisible when focused. No hover-only actions. Use aria-hidden for decorative motion, not meaningful UI. Ensure dynamic announcements are concise.
- Aim for smooth 60fps on capable devices; test on ordinary mobile devices and throttled desktop. Avoid long tasks and unnecessary per-frame work. Degrade motion rather than sacrificing usability.
- Suggested motion-specific initial JS budget: ≤50KB compressed incremental where feasible (existing runtime and shared chunks considered); document any justified deviation. Lazy-load larger below-fold demo code. Do not bundle large videos or 3D assets by default. Reserve aspect ratios to avoid CLS. Avoid animated shadows/filters on large surfaces; use transform/opacity and optimized SVG.
- LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 targets. No forced wait before interacting with navigation or CTAs. Use measured performance, not claims. Pause animations on document hidden and offscreen where applicable. Avoid scroll-driven animation for low-power devices when profiling indicates problems.

## 7. Acceptance tests for the highly animated experience

- [ ] Hero includes a visible choreographed layered product scene and an original-logo-inspired moving path, not just a fade-up.
- [ ] ERP showcase has meaningful scroll-linked steps with accessible manual controls and a mobile fallback.
- [ ] AI demo has genuine verified or clearly labelled sample workflow, controls and a stable final state; no unapproved financial actions.
- [ ] FBR data flow (if present) and implementation timeline have purposeful animated connectors/progress.
- [ ] Capability cards, navigation, buttons and product switches feel responsive and consistent; effects do not impede clicking or focus.
- [ ] Reduced-motion and JS-disabled content remain fully usable; auto-play pauses when hidden/offscreen and can be stopped.
- [ ] No scroll hijacking, layout shifts, invisible focused elements, unapproved claims or heavy dark effects.
- [ ] Desktop and mobile visual checks completed; test throttling, touch, keyboard, tab visibility, route changes, replay and rapid tab switching.
- [ ] Measure performance before/after; report results and any compromises, including screenshots or short screen recordings if the environment supports them.

The desired output is an implemented, visibly premium animated website in the existing project—not an animation pitch, static screenshots or generic fade effects. Use professional judgment to adjust timing and scene composition without changing business scope or brand colours.
