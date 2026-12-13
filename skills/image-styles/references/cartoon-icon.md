# cartoon-icon

Aliases: icono-caricaturesco, cartoon icon.

Bright, flat children's-cartoon illustration that fills a square canvas and
can be traced to vector without cleanup.

## Rules

| Rule | Prompt wording |
|---|---|
| Ratio 1:1 | `square 1:1 format` |
| Few colours | `max 6 colors` (dark navy outline included) |
| Solid colours | `flat solid colors only, no gradients, no shading on any surface, no textures` |
| Bright colours | `bright saturated colors` |
| Fills the whole canvas | `solid background reaching all four edges, no white margins, no frame, no rounded tile` |
| Children's animation style | `children's cartoon style, simple rounded shapes, friendly` |
| Easy to vectorise | `bold clean dark navy outlines of uniform thickness, minimal detail, no glossy highlights or reflections, no cast shadows, no text` |

## Variables

| Variable | Required | Default |
|---|---|---|
| `{subject}` | yes | — |
| `{background}` | no | let the generator pick one bright solid colour |

## Prompt template

```text
{subject}, large and centered, filling most of the canvas.
Children's cartoon style illustration, square 1:1 format. Flat solid colors only,
max 6 bright saturated colors, no gradients, no shading on any surface, no textures,
no glossy highlights or reflections, no cast shadows. Bold clean dark navy outlines
of uniform thickness, simple rounded shapes, minimal detail, easy to vectorize.
Solid {background} background reaching all four edges, no white margins, no frame,
no rounded tile, no border, no text.
```

If `{background}` has no value, write `Solid flat background color reaching…`.

For buildings and other subjects that invite detail, add after the subject:
`Plain surfaces with no brick, stone or wood texture, at most two windows.`

## Checklist

- [ ] Square, background reaches all four edges.
- [ ] 6 colours or fewer, counting the outline.
- [ ] No gradients, shading, highlights, reflections or cast shadows.
- [ ] Outline is dark navy and of even thickness.
- [ ] No text, no fine texture (bricks, planks, grain).
- [ ] Subject is large; it would trace cleanly in a vectoriser.

## Known failures and edit fixes

Found while making the masters. Attach the image and send the fix, ending with
`Keep everything else identical.`

| Failure | Edit instruction |
|---|---|
| White glossy highlights (on metal, glass, eyes) | `Remove all white glossy highlights and reflections.` |
| Reflection on lenses or windows | `Make the lenses/windows solid flat navy with no reflection.` |
| Shading on one side of an object | `Remove all shading on the <part> so it is one flat <colour>.` |
| Cast shadow under the subject | `Remove the shadow under the <subject>.` |
| Extra colour close to another one | `Merge the <colour A> into the <colour B>.` |
| Detail lines in a lighter tone of the fill | `Draw the <detail> lines in the same navy as the outlines.` |
| Wood planks, bricks or other texture | `Make the <part> one flat <colour> with no <texture> lines.` |
| Subject too small | Edits tend to ignore zoom: regenerate with `fills 90% of the canvas height`. |

## Masters

All in `assets/cartoon-icon/`. Attach all three when generating.

| File | Subject | Background | Colours |
|---|---|---|---|
| `ref-01-belltower.jpg` | Village church bell tower | blue | blue, cream, red, yellow, green, navy |
| `ref-02-cactus.jpg` | Cactus in a pot with sunglasses | yellow and blue | yellow, green, navy, orange, blue |
| `ref-03-rocket.jpg` | Rocket taking off | blue | blue, red, yellow, green, white, navy |

The masters are JPEG exports; replace them with PNG versions when available
(update this table and keep the file names' stem).
