---
name: vultus-visual-prompt
description: Writes image-generation prompts that match the exact visual style of the VULTUS YouTube channel (@vultus-us) — Machiavelli / power / stoic-strategy thumbnails and scene images. Use this whenever the user asks for a VULTUS-style image, a "Machiavelli channel" thumbnail, a dark-psychology / power / wealth / discipline video visual, a prompt for Midjourney, Flux, Ideogram, ChatGPT/DALL·E, Leonardo or Higgsfield in "that channel's style", or pastes a video title and wants the thumbnail or scene prompts for it.
---

# VULTUS visual prompt

Every rule here comes from the channel's real thumbnails (see `reference-thumbnails.jpg`,
8 recent uploads). The channel has not published its own prompts, so this skill matches what
its images show and does not add a new style. Keep to these rules. Don't add neon, anime,
3D render, cyberpunk or photo-real stock looks, because nothing on the channel looks like that.

## 1. Image style (applies to every image)

- **Medium:** a painterly oil-painting look. Two variants appear on the channel:
  - **A — Old-master oil** (Rembrandt / Caravaggio chiaroscuro): dark brown-black background,
    one warm light source, visible brush texture, muted earth tones. Used for historical
    figures: Roman/Renaissance armored soldier, hooded old sage with an hourglass, Machiavelli.
  - **B — Vintage illustrated painting** (1940s–50s pulp / editorial illustration, clean
    semi-realistic rendering, rich saturated warm colors). Used for modern power scenes: men in
    tailored suits at a desk, in a private club, in a restaurant booth.
- **Lighting:** warm golden / amber interior light, candlelight or desk-lamp glow, deep shadows.
- **Palette:** browns, gold, olive, oxblood/deep red, black. A strong red appears in one place
  (red suit, red cape, red velvet booth, red bow tie, gift ribbon).
- **Subject:** one main male figure, **centered, facing the camera, waist-up**, calm, stern,
  in control, sometimes with a faint knowing smirk. If other people are present they are angry,
  pleading or pointing at him, and he stays composed. That contrast is the core idea.
- **Archetypes used:** Niccolò Machiavelli (black Renaissance robe, short dark hair, gaunt);
  a silver-haired 1950s executive in a suit; a slick-haired mob-boss type with a cigar; a samurai;
  a Roman/Renaissance armored warrior; a hooded old sage.
- **Symbolic props laid out in front of him** (a table or desk): Venetian mask, golden crown,
  chains, antique clock, hourglass, coiled snake, puppet strings/marionette, mirror, wine glass,
  quill and parchment, stacks of cash, gold coin piles, a wrapped gift, cigar smoke.
- **Settings:** wood-paneled study with bookshelves and candles; a detective-style board with red
  string, maps and photos; a smoky gentlemen's club; a red velvet restaurant booth; a moonlit
  battlefield with arrows bouncing off a warrior.
- **Framing:** 16:9, cinematic, symmetrical, highly detailed, no text inside the image.

## 2. Thumbnail layout (how the text is added)

The text is never generated inside the image. The final thumbnail is:

1. A **solid black band across the top, about 22–28% of the height**.
2. A **2–4 word headline** centered in that band. **All white except one keyword in red (#E10600–#FF1A1A)**
   (e.g. "DON'T **FIGHT** BACK!", "Let These **Go**", "Think **Ahead**", "Don't Take the **Bait**").
   Some thumbnails have no red word ("DANGEROUSLY RICH!", "Say No").
3. Two font styles are used. Pick one per thumbnail:
   - **Heavy geometric sans, ALL CAPS** (Montserrat ExtraBold / Black). Usually ends with "!".
   - **Classic serif, Title Case** (Times New Roman / Georgia, regular weight, large).
4. The painting fills the rest of the frame, under the band.

Generate the art at 16:9 with empty headroom at the top, or crop it to sit under the band.

## 3. Prompt template

Fill in the brackets from the video title. Keep the order and wording.

```
[Variant A: Classical old-master oil painting, Rembrandt and Caravaggio chiaroscuro, visible brushstrokes, dark brown background, single warm light source |
 Variant B: Vintage 1950s illustrated oil painting, semi-realistic editorial illustration, rich warm saturated colors, golden amber lighting],
[MAIN FIGURE: e.g. a stern silver-haired executive in a tailored red suit / Niccolò Machiavelli in a black Renaissance robe],
centered, facing the viewer, waist-up, calm and composed expression with a cold knowing gaze, [ACTION: e.g. fingers steepled / raising a palm to refuse / holding stacks of cash],
[OPTIONAL CONTRAST: two angry men on either side pointing and shouting at him while he stays unbothered],
[SETTING: e.g. dark wood-paneled study with bookshelves and lit candles],
[PROPS on the table in front of him: e.g. a Venetian mask, golden crown, chains, antique clock, coiled snake, puppet strings],
deep red accent, warm golden candlelight, deep shadows, cinematic symmetrical composition,
highly detailed, dramatic, moody, 16:9, empty dark space at the top, no text, no letters, no watermark
```

Add the platform's own settings when you know the tool: Midjourney `--ar 16:9 --style raw --v 7`;
Ideogram/Flux/ChatGPT: say "16:9 landscape". Use negatives where the tool supports them:
`text, letters, watermark, anime, 3d render, cartoon, neon, cyberpunk, photograph, blurry`.

## 4. How to answer

When given a video title or topic:

1. Choose the variant (A for historical/philosophical topics, B for modern money/status/social topics).
2. Turn the title into one clear visual metaphor: the composed figure plus 1–3 props that stand
   for the lesson. Take props from the list above where they fit.
3. Output:
   - **Image prompt** (the filled template, one paragraph)
   - **Headline**: 2–4 words, with the red word marked, plus the font style
   - **Negative prompt**
4. If the user asks for scene images for the whole video (not the thumbnail), use the same style
   block for every scene so the set matches. Change only the figure, action, setting and props,
   and leave out "empty dark space at the top".

## Worked examples (taken from real channel thumbnails)

**"10 Principles So That Nothing Can Break You"** → headline: Stay **Unbreakable** (serif)
> Vintage illustrated oil painting, rich warm saturated colors, a stoic samurai in green lacquered
> armor kneeling centered facing the viewer, gripping a katana planted in the ground, calm unshaken
> expression, dozens of arrows bouncing off his armor with sparks, moonlit night sky with a large
> full moon, dark blue mountains, golden-orange battlefield ground, cinematic symmetrical
> composition, highly detailed, dramatic, 16:9, empty dark space at the top, no text

**"6 Gifts You Must Never Accept From Anyone"** → headline: Say No (serif, all white)
> Vintage 1950s illustrated oil painting, golden amber lighting, a silver-haired man in a navy
> suit and red tie seated in a red velvet restaurant booth, centered, calm stern expression,
> raising one palm to refuse a wrapped gift with a red ribbon offered by a hand from the edge of
> the frame, steak dinner on the table, wisps of smoke, deep red accent, cinematic, highly
> detailed, 16:9, empty dark space at the top, no text
