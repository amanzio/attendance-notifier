# Frontend agent instructions

Read `../AGENTS.md` first. Secret restrictions apply to frontend, build scripts and browser logs.

## Tools / skills
Angular CLI, standalone components, TypeScript, Angular Signals, SCSS; consult `../docs/SKILLS.md`.

## Organization
`src/app/core/` (app infrastructure), `shared/` (actually reused components), `features/` (schedule, attendance, trainer, notifications). Components render and handle interaction; services communicate with API; backend enforces business rules.

## Approved visual source
Read `../docs/design/DESIGN.md` and visually inspect `../docs/design/mockup.png`. The approved **editorial agenda-first** look and both **light and dark** themes apply to every screen. Original visual label "CoursSync" should be replaced with actual app name "attandance-notifer" where appropriate; do not invent extra functionality from mockup text.

Reuse design tokens, theme switch, mobile navigation, responsive layouts. Use accessible semantic HTML, labels, keyboard focus, status text alongside color. No additional heavy UI/state framework by default.

## Validation
Build and relevant tests; inspect desktop/mobile and both themes. Handle loading, empty and error states. Do not use real credentials in screenshots or mocks.
