# Component sources

Read this when a task adds icons, a ready-made component or a ready-made service, and when writing the blueprint's reuse plan. Reusing a maintained component saves code and tokens; these sources are optional and this skill does not install or pin them. Most are React with Tailwind and the shadcn CLI. Before adding one, confirm the project's stack matches, the chosen design direction wants the effect, and the license allows the use.

## Make it look like it belongs

- Restyle every piece to the project's tokens: its colours, typeface, radius and spacing. Remove the library's demo palette, glows and gradients.
- Pick pieces that serve the page's idea. Many showcase effects (aurora and gradient backgrounds, glowing borders, glass cards, logo marquees, sparkle text) are the generic AI look the direction skills ban; use them only when the direction asks for them.
- One icon family per site, and at most one signature interactive piece per page.
- Motion only where it means something, with a `prefers-reduced-motion` fallback when the component has none. Keep keyboard and screen-reader access.
- Check it rendered at phone and desktop widths before calling it done. Don't install a package for an effect a few lines of CSS can do.

## Install safely

- Use the install command from the component's own page or README, copied exactly; never guess a package or registry name from a display name.
- For npm packages, confirm the maintainer or repository matches the source below.
- Components copied into the project become its code: keep the license notice the source asks for. Authors and licenses: [credits](https://github.com/generosomm/universal-web-dev/blob/main/CREDITS.md#referenced-not-installed).

## Sources

| Source | License | Good for |
| --- | --- | --- |
| [FeralUI](https://feralui.dev) (mortspace) | MIT per piece | Playful physics. npm: `pullcord`, `playcaptcha`, `feral-blob`, `feral-fur` (not `fur`, another author's package). Copy `src`: `stamp`, `liquid-glass-tip`. DeskFolio and AniMaps have no license: don't copy |
| [Motion Primitives](https://motion-primitives.com) | MIT | Restrained motion building blocks, such as text effects |
| [Magic UI](https://magicui.design) | MIT | Animated sections and effects; filter hard against the generic-look list above |
| [Cult UI](https://www.cult-ui.com) | MIT | Tactile shadcn components: docks, toolbars, expandable cards |
| [Animata](https://animata.design) | MIT | Small interaction and animation snippets |
| [React Bits](https://reactbits.dev) | MIT + Commons Clause | Text, background and interactive effects |
| [Canvas UI](https://github.com/DavidHDev/canvas-ui) | MIT + Commons Clause | Optional effects over usable HTML; check experimental API support, fallback, reduced motion and actual target browsers before choosing |
| [Animate UI](https://animate-ui.com) | MIT + Commons Clause | Animated versions of common shadcn components |
| [Sonner](https://sonner.emilkowal.ski) | MIT | Toasts that feel physical |

Check the exact component/version license before copying. React Bits and Canvas UI permit use within products but restrict redistributing components/tools as libraries, templates or asset packs. Do not bundle their source into this skill or a paid starter. License terms and runtime support are separate checks.

## Icons

| Source | License | Notes |
| --- | --- | --- |
| [Lucide](https://lucide.dev) | ISC | Default outline set, framework packages for most stacks |
| [lucide-animated](https://lucide-animated.com) (pqoqubbw) | MIT | added with the shadcn CLI, as its site shows; adds `motion`, no reduced-motion fallback |
| [itshover](https://itshover.com) | Apache-2.0 | Animated hover icons |
| [Tabler](https://tabler.io/icons), [Phosphor](https://phosphoricons.com) | MIT | Larger sets; Phosphor has several weights |

FeralUI's claw-machine captcha (`playcaptcha`) runs in the browser and is not bot protection: keep server-side rate limits and spam defenses, and offer an accessible way through.

## Ready-made services

Prefer a maintained service to building the same thing from scratch, when it fits the stack, the budget and the data rules:

- Sign-in: the stack's auth library or a provider (Supabase Auth, Clerk, Auth.js, Better Auth) instead of hand-written password storage.
- Payments: the provider's own hosted checkout (Stripe Checkout, PayPal) instead of handling card numbers.
- Forms and email: a form or email service (Resend, Postmark, Formspree, the host's form handling) with delivery checked for real.
- Content the owner edits: a CMS (Sanity, Decap, WordPress) or the host's own editor, chosen by who updates the site.
- Files and images: the host's or database's storage with upload limits and access rules from [security](security.md#uploads-a01-a05).

## Reuse check

List every reused part in the blueprint's reuse plan. Before adding one, check: the license allows the use; it is maintained (recent releases, open issues answered); it fits the chosen stack; its free tier and costs are stated without promising they stay free; and the install command comes from its own page. Record parts that failed the check and why.
