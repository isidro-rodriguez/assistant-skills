# pyrography

Aliases: pirograbado, grabado a fuego, pyrography.

A drawing burned into a surface with a hot pen: burnt-brown contours, parallel
hatching, cross-hatching and stippling, with edges that fray out instead of
ending in a cut. The motif sits on a flat warm paper colour, so it blends into
a page of that colour (the house style of an illustrated interactive novel).

## Rules

| Rule | Prompt wording |
|---|---|
| Any ratio | No ratio of its own: `{ratio}` only when the user asks for one, otherwise no ratio wording at all |
| Burnt browns only | `Burnt-brown linework only` with the five browns of the palette below; `black ink, pure black` in AVOID |
| Line with weight | `Contour line varies in weight: heavier on the shadow side and contact points, thinner or broken on the lit side.` |
| Shading by hatching, never gradients | `Shading only with parallel hatching that follows the form, cross-hatching in the deepest shadows, and stippling for soft midtones. No smooth gradients, no blending.` |
| Handmade | `Slight handmade irregularity: uneven stroke lengths, occasional darker burn dots where the pen paused.` |
| Frayed edges, no frame | `Edges of the motif dissolve into loose, open, frayed strokes; never a straight horizontal cut or an artificial geometric silhouette; no frame, no border, no box.` |
| Paper-coloured background | `plain flat warm paper-coloured background ({background})`; the lightest areas of the motif are the bare background, not white |
| Isolated motif | `isolated {subject}, … of the canvas, empty margin`; `full scene, panoramic view, detailed background` in AVOID |
| Readable small | `Enough contrast to stay readable when the image is shown small.` |
| Not another technique | watercolour, vector, comic, sepia photo, 3D… in AVOID |

## Variables

| Variable | Required | Default |
|---|---|---|
| `{subject}` | yes | — |
| `{ratio}` | no | none: the style fixes no ratio. If the user gives one (`square 1:1`, `landscape 3:2`, `portrait 9:16`…), write it with the canvas size the generator offers |
| `{framing}` | no | `isolated motif, about 70% of the canvas, empty margin on all four sides` |
| `{background}` | no | `#EBD5B5` (the colour of the novel's pages) |
| `{setting}` | no | `Contemporary setting, year 2023, Mediterranean Europe: clothing, buildings, furniture, vehicles and tools of 2023, nothing period-looking.` Write `—` to drop the line |

## Prompt template

```text
Pyrography illustration: a drawing burned into a surface with a hot pen,
reproduced as artwork on a plain flat warm paper-coloured background ({background}).

SUBJECT: {subject}
FRAMING: {ratio} canvas, {framing}

TECHNIQUE:
- Burnt-brown linework only: deep burnt brown (#541C08) for contours and dense shadows,
  darkest brown (#2E0902) only in the very densest spots, mid brown (#995B31) for main hatching,
  light toasted brown (#DCAE83) for soft midtones; the lightest areas are the bare background colour.
- Contour line varies in weight: heavier on the shadow side and contact points,
  thinner or broken on the lit side.
- Shading only with parallel hatching that follows the form, cross-hatching in the deepest
  shadows, and stippling for soft midtones. No smooth gradients, no blending.
- Slight handmade irregularity: uneven stroke lengths, occasional darker burn dots
  where the pen paused.
- Edges of the motif dissolve into loose, open, frayed strokes; never a straight horizontal
  cut or an artificial geometric silhouette; no frame, no border, no box.
- Enough contrast to stay readable when the image is shown small.
- {setting}

BACKGROUND: one plain flat colour ({background}) reaching all four edges. The drawing may
reach the canvas edges, but it must fray out there, never end in a straight cut.
No white, no paper texture, no grain, no transparency, no shadow under the motif,
no gradient, no vignette, no decorative fill.

AVOID: full scene, panoramic view, detailed background, photography, photorealism, 3D render,
watercolor, gouache, painterly brushstrokes, flat vector art, comic style, sepia photo,
black ink, sepia ink pen drawing, pure black, white background, white highlights,
text, letters, numbers, invented words, pseudo-letters, logos, brand names,
frames, borders, vignette, coffee stains, burnt edges, torn paper, aged parchment,
medieval ornament, calligraphy, wax seals, fantasy elements.
```

If `{ratio}` has no value, write `FRAMING: {framing}`. If `{setting}` is `—`, delete that technique line. If the subject must carry
text (a sign, a document), replace `text, letters, numbers,` in AVOID with
`Only these words are readable, copied letter by letter: "…". No other words,
letters or numbers anywhere.` and put the exact words in the subject.

## Checklist

- [ ] The ratio asked for, if any; background is one flat paper colour edge to edge, with no white anywhere.
- [ ] Only burnt browns; no black, no other hue.
- [ ] Shading is hatching, cross-hatching or stippling; no smooth gradient.
- [ ] The motif's edges fray out; no straight cut, frame or box.
- [ ] Objects are drawn in the same technique (no photorealistic part, plastic or reflections).
- [ ] No text, or only the exact words requested.
- [ ] Still readable as a thumbnail.

## Known failures and edit fixes

Found while making the novel's illustrations. Attach the image and send the fix,
ending with `Keep everything else identical.`

| Failure | Edit instruction |
|---|---|
| White background or white margins | `Make the whole background one flat {background} colour, with no white anywhere.` |
| Paper texture, grain or vignette in the background | `Make the background one flat {background} colour with no texture, grain or vignette.` |
| One object drawn photorealistically (pen, phone, glass) | `Redraw the <object> in the same burnt-brown pyrography as the rest: outlined and hatched, no transparent plastic, no rubber, no realistic reflections.` |
| Motif ends in a straight cut at the bottom | `Let the bottom of the <motif> dissolve into loose frayed strokes instead of a straight cut.` |
| Invented text or pseudo-letters on signs and papers | `Leave the <sign/paper> blank, with no letters at all.` |
| Black lines | `Draw every line in burnt brown (#541C08), never black.` |
| Burnt or torn paper edges, stains | `Remove the burnt edges, tears and stains.` |
| Paper or sheets drawn almost square | Edits rarely fix proportions: regenerate with `standard A4 portrait sheets (proportion 1 : 1.414, clearly taller than wide, never square)`. |
| Motif too large or too small | Edits tend to ignore zoom: regenerate with an explicit share (`fills about 65% of the canvas height`). |

## Masters

All in `assets/pyrography/`, PNG on the `#EBD5B5` background. One is landscape 3:2, one portrait 2:3 and one square, so no ratio dominates; the ratio is never taken from them. Attach all three when
generating with the default background; with another `{background}`, attach them
for technique only and say so (`Use the attached images for technique only; the
background colour is {background}.`).

| File | Subject | What it shows |
|---|---|---|
| `ref-01-street.png` | Street roadworks seen from a balcony, landscape 3:2 | Street scene: buildings, cars and figures in perspective, edges frayed on all four sides |
| `ref-02-coat-stand.png` | Wooden coat stand with a raincoat, a scarf and an umbrella, portrait 2:3 | Isolated object: hatching on wood, fabric folds and knit, floor tiles fraying out |
| `ref-03-bearded-man.png` | Bust of a bearded man | Character: face modelling, dense hatching in hair and beard, frayed shoulders |

`ref-01` and `ref-03` are the novel's raw illustrations (DALL·E / ChatGPT image generation,
on white) with the white multiplied into `#EBD5B5`. `ref-02` was generated directly on
`#EBD5B5` with this style's template and one edit (darker, denser hatching); it is an
832 × 1248 JPEG export saved as PNG: replace it with a PNG export when available
(keep the file name).
