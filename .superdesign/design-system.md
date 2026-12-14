# StockStory design system

Reading this as: an internal inventory dashboard for warehouse administrators and staff, in a clean Indonesian retail-operations visual language, dial ENERGY 2 / RHYTHM 2 / MOTION 1.

## Design intent

- Keep the existing StockStory identity and red primary action color.
- Make the information hierarchy calmer and faster to scan; reserve semantic colors for stock/inbound/outbound states.
- Use a neutral light canvas, compact but breathable panels, purposeful card-size variation, clear labels, and real data only.
- No decorative gradients, glows, bento mosaic, fake statistics, or marketing-style content.
- Motion stays to meaningful state/press feedback and respects `prefers-reduced-motion`.

## Existing tokens

- Primary: `#b70011`; dark primary: `#8c000d`; light primary: `#e6001a`.
- Page background: `#f8fafc`; card/sidebar: `#ffffff`.
- Text: `#1e293b`, secondary `#64748b`, muted `#94a3b8`.
- Border: `#e2e8f0`; success `#16a34a`; warning `#f59e0b`; danger `#dc2626`; info `#2563eb`.
- Font: Inter with system sans-serif fallbacks.
- Radii: 6px / 10px / 14px / 20px.
- Motion tokens: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`; `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)`.

## Product constraints

- Stock values, categories, and activity are user data. Do not invent totals or extra analytics.
- All filters and profile inputs must remain real form controls wired to Flask routes.
- Role and username are read-only profile/security information.
- At mobile widths, cards stack and tables remain horizontally contained; no page-level horizontal overflow.
