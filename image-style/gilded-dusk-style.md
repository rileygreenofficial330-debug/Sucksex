# GILDED DUSK

*A style that paints the present as if a 19th-century master had found it in a museum storeroom.*

---

## The Philosophy

**Light is the subject, and everything else is what the light happens to touch.** Every image in this style has one source of light: a tall window, a low sun, or a gap in the clouds. That light comes in at a slant and lands on one place. The rest of the frame sinks into warm umber shadow that you can still read. Nothing is lit evenly. The eye goes where the light falls, and the dark areas around it act as the frame. The light should feel staged, as carefully placed as in a Dutch interior that took a full season to paint, never as if someone switched on a lamp.

**The palette is aged varnish.** Colors sit in a narrow range of amber, ochre, raw umber, and smoky olive, with old cream in the highlights. Pure white and pure black never appear: the brightest tone is a candlelit cream, and the darkest is a brown deep enough to fall into. Cool colors are allowed in one small, desaturated place only: a grey-blue sky, a pewter river, or the cold glow of a screen. That single cool note makes the warm colors around it look even warmer. The whole picture looks as if it was painted in color and then left under a hundred years of yellowed varnish.

**The brushwork has to show.** Edges are lost and found. A shoulder catches the light with a firm, loaded stroke and then dissolves into the dark behind it. Walls are built from broken, overlapping marks of nearly the same value. Fabric hangs in long vertical strokes, and a pile of papers is a few quick flicks of the knife. You should be able to see canvas weave in the shadows and thick paint in the highlights. Get close and it breaks into marks; step back and it pulls together into a room. Every stroke should look deliberate, the kind of control that takes decades to learn.

**The figure is small, turned away, and in thought.** People are seen from behind, in profile, or looking away, and they are never posed for the viewer. They are working, reaching, reading, or waiting. The composition is off-center and follows the rule of thirds, with deep recession: a dark near edge, a lit middle ground, and a far plane softened by haze. The best images slip one modern object into an otherwise classical world, such as a monitor in a candlelit study, and paint it with the same patience as everything else so it looks like it belongs.

**It is presented like a film still.** The painting is shown as a 16:9 frame with softened corners on near-black. A single line of narration sits low and centered in a heavy, warm-white serif with a soft shadow. Text is used sparingly and only for that line. The result should look like a lost oil painting that someone spent weeks restoring, frame by frame, and then put to a voice.

---

## Proven Setup (this produced `exact-style-library.png`)

- **Tool:** Higgsfield. Model `nano_banana_pro`, 16:9, 2k. It works on the free plan.
- **Style references:** your 3 frames with subtitles and watermarks cropped out, saved as `refs/ref1-3.jpg` (Higgsfield media ids `3cc3da18…`, `3bef6fa3…`, `29986168…`).
- **Prompt formula:** "Paint a NEW scene in the EXACT same painting style as the reference images: same 19th-century academic oil painting technique, same loose visible impasto brushstrokes, same warm amber, ochre and raw-umber palette under aged yellowed varnish, same golden chiaroscuro lighting, same soft atmospheric haze and canvas texture. Do not copy the reference compositions. Scene: **[YOUR SCENE]**. Off-center rule-of-thirds composition, cinematic 16:9, contemplative mood, museum masterpiece. No text, no watermark, no subtitles, no frame."

The reference images are what lock in the exact look. A text prompt by itself only gets close.

## The Exact Recipe (use this to generate more)

**Master prompt (paste this, then replace the bracketed scene):**

> 19th-century academic oil painting, [SCENE], Romantic realism in the manner of the Barbizon school and the Hudson River School, single dramatic shaft of warm golden window light, deep chiaroscuro, warm umber shadows, amber and ochre palette with aged yellowed varnish, visible loose impasto brushstrokes, lost-and-found edges, soft atmospheric haze, canvas texture, figure seen from behind or in profile, contemplative mood, museum masterpiece, cinematic 16:9 composition

**Negative prompt:**
`photorealistic, 3D render, CGI, digital art, anime, cartoon, smooth airbrushed skin, neon, saturated colors, pure black, pure white, HDR, sharp vector edges, modern lighting, lens flare, text, watermark`

**Settings by tool:**

| Tool | Settings |
|---|---|
| Midjourney | `--ar 16:9 --style raw --stylize 250` (to lock the look, add one of your four reference frames as `--sref <image> --sw 300`) |
| Flux / SDXL | CFG 4–5, roughly 30 steps, with an "oil painting / classical art" LoRA at about 0.7 |
| Higgsfield / Kling / Runway (video) | Start from the still and use a slow push-in or parallax camera move. Keep motion minimal, like a painting that is breathing. |

**Scene vocabulary that fits:** old-master study crowded with gilt frames · Mediterranean ruined village above a still river · Roman soldier pointing toward a horizon · a pale young scholar slumped in a tapestry chair · candlelit library with a glowing screen · a cloaked traveler at dusk on a stone road.

**Palette (sampled from your reference frames):**

| Role | Hex |
|---|---|
| Deepest shadow | `#201712` |
| Umber shadow | `#2E231C` |
| Burnt sienna | `#462D1C` |
| Warm mid-tone | `#514231` |
| Olive wall | `#5A5243` |
| Raw umber | `#7C6A4D` |
| Smoky grey-olive | `#867D69` |
| Ochre light | `#A99268` |
| Cool sky / screen | `#A4A5A1` |
| Candle cream highlight | `#C5B07E` |

**Measured from your frames:** average saturation is about 0.37 for interiors and 0.15 for landscapes. The dominant hue sits around 25–49°, which is the amber/ochre range. Average luminance is 54–118 out of 255, so the images are mostly dark and lit in pools.

**Finishing for video frames:**
- **Frame:** 16:9 with about 34 px rounded corners on near-black (#080706).
- **Vignette:** heavy, pulling the edges in by about 60%.
- **Grain:** light film grain.
- **Subtitles:** bold warm-white serif (Georgia Bold or Lora Bold), roughly 5% of frame height, centered in the lower sixth, with a soft black drop shadow.
