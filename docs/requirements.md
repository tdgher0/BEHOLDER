# Product requirements and verification

Visitors can study art without registering, on a phone or desktop. Operators publish evidence-backed work without running a personal computer.

| Requirement | Acceptance evidence |
| --- | --- |
| Twelve guided works and a separate shuffled collection | web/e2e/tour.mjs and smoke/exhaustion.mjs |
| Answer lock, correct and wrong feedback, explanation, source and zoom | smoke/mobile.mjs and tour.mjs |
| Fit the viewport without page scroll | gallery.mjs tests artwork, reveal and story at multiple sizes |
| Keyboard control and accessible labels | accessibility.mjs tests three engines and axe WCAG A/AA rules |
| Survive image outages and failed storage | smoke/recovery.mjs, smoke/exhaustion.mjs and online recovery in accessibility.mjs |
| Preserve provenance, uniqueness and rights | exhibition.verify, tests and pack checksums |
| One monthly scheduled import with recovery | exhibition.daily, schedule.json and Production health |
| Free static hosting, bounded active content and 49-line modules | test_rotation.py and exhibition.release_checks |
| Track startup performance | npm run test:perf, compare median results on the same device and network profile |

Before accessibility sign-off, manually test NVDA and VoiceOver reading order, option state, correct and incorrect announcements, dialog dismissal, focus restoration and zoom at 200%. Record OS, browser, assistive technology version and failures. Automated checks cover a subset. Network recovery assumes an already loaded app. A first visit requires connectivity.
