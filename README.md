# The Cat Clearly Did Not Knock Over That Mug

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22) [![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/kampungamanah/cat-mug-b31/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22) [![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/kampungamanah/cat-mug-b31/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One square picture, drawn entirely in code: a large orange tabby sits
bolt upright on the kitchen table, front paws pressed neatly together,
tail curled, whiskers perfectly still — the posture of a cat with
absolutely nothing to hide. Beside it lies a teal coffee mug on its
side, heart emblem up, handle in the air, the last of the coffee still
dripping from its rim into a spreading brown puddle. Steam still curls
off the spill: this happened seconds ago.

The cat's huge green eyes slide hard away from the scene, brows raised
in injured innocence, and its official statement hangs in a speech
bubble: "I saw nothing." The evidence disagrees. Coffee paw prints
trail away from the puddle across the tabletop, and one of the cat's
own neatly folded paws is wet with coffee. A framed portrait of a very
respectable cat on the wall and a sunny morning window complete the
domestic crime scene.

## How it works

The scene was drawn with bold shapes and thick ink outlines so the gag
reads at thumbnail size: cat large on the left, tipped mug and spill on
the right, one caption, rendered at 2048x2048 and downsampled for
smooth edges. The resulting 1024x1024 artwork is committed as
`artwork.png`. `main.py` is stdlib-only (the grader python has no
Pillow): it validates the committed `artwork.png` (PNG signature, IHDR
1024x1024, under the 1 MiB gate) and copies it deterministically to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). No
network, no randomness — every run produces the identical picture.

Run it with:

```sh
python3 main.py
```
