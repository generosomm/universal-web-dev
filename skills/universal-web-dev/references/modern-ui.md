# Modern, not AI-made

Read this before choosing any colour, typeface or layout: before the 3 sketches, not after. People judge a new site against what they use all day: their phone, Instagram, TikTok, Facebook, X, Spotify, Claude, ChatGPT and Codex, Gemini, Grok, and pages like Apple's. Take how those work, never their logos, exact colours, fonts or screens. The brief, the brand and an accepted design still win.

## 1. Look at real ones first

If you have a browser or web tool that may open outside sites, open 2 or 3 before sketching: the leaders for this kind of site from [popular sites by category](site-examples.md), and one from the list above that fits the job. Look at the screen, don't only read about it: how much of it is picture, how big the biggest words are, how many things are coloured, what happens when you tap an item. Write one line for each in your reply: what you take and what you leave. They go into DESIGN.md once a design is picked, not before: that file means a design was chosen. If you can't open them, use that category's row and the numbers below, and say they weren't opened this time.

They come in two families. Choose one for each screen before sketching, and say which:

- **Picture-led** (Instagram, TikTok, Marketplace, Spotify, Apple): people came to look and pick. Sections 2 and 3.
- **Quiet** (Claude, ChatGPT, Codex, Gemini, Grok): people came to ask, find or get work done. Section 5.

A business system is usually both: a quiet shell and first screen, with picture-led lists inside it.

## 2. Picture-led: what differs from the AI habit

Measured on the first two screens of Apple, TikTok, Instagram and Spotify, and on screens an AI made by habit:

| | Real ones (desktop) | AI habit |
| --- | --- | --- |
| Screen covered by pictures | a third to nearly all | 0 to 10% |
| Buttons filled with colour | 0 or 1 | one on every row or card |
| Full-width divider lines | 0 to 2 | one under every row |
| Where colour comes from | the pictures | a blue button and coloured status pills |

So:

1. **The picture is the design.** Give every item, person, service or place its own picture, larger than its text, touching the edge of its tile. An item list is a grid or rows of pictures with two short lines, never a bare table of words.
2. **No buttons on items.** Tap the item to open it; its one main action is there. A quick action, if the job needs speed, is one small plain round icon, the same grey for all.
3. **The interface has no colour of its own.** Black, white and greys, light and dark. The selected tab or chip is solid black on light, solid white on dark. One accent at most, on one button per screen. A status is a word with weight, or a mark on the picture; only what needs action gets a colour.
4. **Space and surface divide, not lines.** Whole sections change surface: white, light grey, near-black. Tiles are plain fills with large corners (20 to 28px; 6 to 12px in a dense grid), no border, no shadow. Shadow and glass only for what floats over pictures.
5. **One very large thing.** Public page: a headline of 48 to 96px, weight 500 to 650, tight spacing, a few words, with 17 to 21px text under it. App: the number, photo or name people came for, 3 times the text size or more. Size makes it strong, not weight: 800 and 900 everywhere look like a poster template. In captions, the first words are dark and bold and the rest runs on in grey.
6. **Let it run off the edge.** Galleries scroll sideways with the next tile showing; large pictures are cropped by their tile. A picture fills its tile or its whole section; it isn't half of a split box.
7. **Few words.** Under 300 letters on the first screen of a public page. No line that explains the interface ("Tap In or Out to record a change").

## 3. No photos? Make the pictures

"No stock photos" never means no pictures. Ask for real ones first ([choices](blueprint.md#questions): their own phone photos, a photo day, drawn ones for now). Until then make them, one for every item, in this order:

- **Rendered objects**, the closest to a product photo. Describe each real item by its parts in one small file, as [studio-objects.js](../scripts/studio-objects.js) shows, and run [studio.mjs](../scripts/studio.mjs): it lights them all the same and saves a see-through WebP of each, usually under 50 KB. It needs `three` as a development tool only; the finished site loads just the pictures. While it runs it also opens your design pages with their pictures, at `http://127.0.0.1:8790/design-options/picked.html`. Look at every picture and fix the ones a stranger couldn't name.
- **Lit objects** drawn in SVG, when the studio can't run: the real thing, recognisable without its name, filling 70 to 90% of its tile. Build it like a photo: 3 to 5 shapes for the body; a gradient across each round part (dark edge, light band, mid tone, dark edge); a soft white highlight; a darker side; a blurred shadow where it touches the ground; a background of the same hue, lighter at the top. One light direction for the whole set. No outlines, no flat single-colour icons, no emoji.
- **The interface itself as the picture**: a real part of the product, large and cropped.
- **Type as the picture**: a price, count or name at 120px or more, on a full surface.

Make them before the full look is shown, not "during the build": the developer is approving the pictures too. Draw them as shared parts (`<symbol>` or one component per object), so a list, its detail and the first screen show the same picture at different sizes. One object per item: the same tooth with a sparkle or a magnifying glass isn't three pictures. Put them all on one neutral surface; a different pastel behind each is a template habit. Look at each one at the size it is used; redraw any you can't name at a glance. A drawing never pretends to be a photo of the real place, product or staff.

## 4. Start from a pattern people know

| People come to | Pattern | Seen in |
| --- | --- | --- |
| Look through items and pick one | Square picture tiles, price or number first, name, one grey detail; categories down the side or as chips | Marketplace, Instagram Explore |
| See one thing at a time | One picture fills the screen, its words on it at the bottom, plain icons along the edge | TikTok, Reels |
| Be convinced | One idea per full-width section, changing surface, large picture, then a sideways gallery | Apple |
| Follow what's new | Round picture, bold name, grey time, then the thing itself | X, Threads |
| Pick up where they left off | Rows of covers with a title each, a small bar at the bottom for the current one | Spotify |
| Book or order | One search pill that opens step by step, large photos, price and button always in view | Airbnb, food delivery |
| Change settings, fill in details | Groups on a grey page, white rows, plain switches, a sheet for each edit | iOS Settings |
| Ask, search or tell it what happened | One rounded box in the middle, a short question over it, 2 or 3 quiet suggestions under it, a thin side list of recent things | Claude, ChatGPT, Gemini, Grok |
| Work with records all day | Pictures small but still there, the open record beside the list, search from anywhere, keyboard keys | Mail, Linear |

The 3 sketches use three different patterns. Name each one under its title. The business's own idea then makes it theirs: where the accent, the drawings and the wording come from.

## 5. Quiet: the AI-app look

Seen on the first screens of ChatGPT, Codex, Gemini, Grok and Claude Code. What they share:

- **One box is the screen.** A greeting or question of 24 to 36px at weight 320 to 525, then one box 50 to 60px tall with fully round ends: a plus on the left, send or voice on the right, no label or border shouting. Under it, up to 3 suggestions as plain grey rows with an icon.
- **Under 150 letters** on that screen, and a lot of empty space on purpose. Everything else waits behind the plus, the side list or a menu.
- **A thin side list**, about 260px: small icon and name, 13 to 16px, small grey group names (Pinned, Recent), the account at the bottom, one button to fold it away. The current row is a soft grey fill.
- **One surface**, off-white or near-black, both designed. The main button is black on light and white on dark. Colour appears once: the send button, or one soft glow of a single hue behind the box.
- **Work shown as it happens.** What the person said sits in a soft bubble; the answer is plain text on the page. Steps fold into one grey line ("Checked 3 items") that opens on tap.
- **On a public page, the product is the picture:** one real, readable window of it, large, on a calm surface.

For a business system, the box finds an item, a customer or an order and starts the job: typing "3 wood screws out" opens that item ready to confirm. Build only what it really understands, show examples that work, and don't dress a plain search as AI.

Leave their brands with them: Claude's warm paper and serif, Gemini's coloured star and Codex's blue-violet sky are theirs, and the first and last are also what AI pages copy most.

## 6. Bars, sheets and glass

- A phone has 3 to 5 places in a bottom bar that floats, inset from the edges; a wide screen has a narrow side rail or one row on top. The current one is filled.
- Glass belongs only on what floats over pictures or moving content, where there is something to see through it: the bar, a control on a photo, a sheet. A glass header on a plain white page looks like nothing. The CSS is in [soft glass](design-quality.md#compact-soft-glass-a-touch-of-3d).
- Opening an item grows from its picture or slides up as a sheet with a grab handle. It closes by swipe, button and Escape. Press feedback within 100ms; no movement when less motion is asked for.

## 7. Defaults to refuse

Each is fine when the brand or developer asks. As your own choice, choose again:

- White page, one blue, pill buttons, status pills with dots, rows with lines: the admin template, now the most common one for apps.
- Cream or paper page, serif headings, dark green, rust or gold.
- Near-black with one neon. Purple to blue gradients, glowing blobs, gradient text.
- A pastel tile for each card, clip-art drawings, sparkles, extra-heavy headings.
- The same card for everything, four number tiles on top, three icon cards, a headline with two buttons and nothing to look at.
- Small capitals over headings, "01 / 02 / 03", one word in italics, middle dots between facts, arrows on links.
- The colour everyone expects for the trade: green for a clinic or café, navy for finance, pink for beauty.

**Swap test:** cover the name. If another business, or an admin template, could use this page, start again. A new colour doesn't fix it.

## 8. Measure it before you show it

Open the finished look in a browser and run [look-check.js](../scripts/look-check.js) in the page (paste its content into the browser tool's evaluate) at 1280 and 390 wide. Then look at the screenshot next to a real one you opened, and say honestly which looks unfinished. Fill the screen the way real use will: every sample item, enough to run past the bottom, and no row with a hole in it.

| First screen | Public page | App screen |
| --- | --- | --- |
| `pictures` | 40% or more | 25% or more |
| `colouredButtons` | 2 at most | 1 at most |
| `lines` | 0 or 1 | 2 at most |
| `scale` | 3 or more | 2.5 or more |

A quiet first screen is measured differently: `letters` 150 or fewer, `colouredButtons` 1 at most, `lines` 0, one box in the middle.

**In-between widths.** Screens break between the sizes everyone checks. On every finished screen, resize to 360, 600, 768, 900, 1024, 1100, 1280 and 1440 and read `sideways`: it must be 0 at each one. Sign in as the person who sees the most columns and buttons. A wide table scrolls inside its own box or turns into rows; it never pushes the page, and its buttons stay in reach.

Fix what misses and measure again. Sign-in, forms, settings and long text don't need pictures, only the other rows. Put the numbers in DESIGN.md and in your reply. The numbers catch a template; they don't prove it is good, so the look still counts.

## What not to borrow

A screen that could be mistaken for the real app, Apple's fonts (use the system font stack), feeds without an end, sound that starts by itself, fake counts, red dots for nothing. A swipe always has a button that does the same.
