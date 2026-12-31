# Portrait tools: how to redraw a philosopher

These scripts draw every cartoon portrait in the quiz. The finished drawing code is inside the quiz's `index.html`, but it's generated, so change it here and not there. What a portrait should look like is in [CONTRIBUTING.md](../../CONTRIBUTING.md#rules-for-portraits).

## Set up

1. Clone the whole repository with its history, because `beforeafter.py` looks at old versions.
2. Python needs `playwright` and `Pillow`: `pip install playwright pillow`, then `playwright install chromium`.
3. Run the scripts with `python3`, from any folder. The pictures they make land in this one, and git ignores them.

Before changing anything, run `python3 mkjs.py` and then `python3 cmp.py`. It must say `changed: []`. If it lists names, stop: someone has changed the faces in `index.html` without changing them here. Undo with `git checkout index.html`.

## The files

| File | What it does |
|---|---|
| `mkjs.py` | The drawing engine and nearly every face. Writes `faces.js`. |
| `specs.txt` | Older faces as short letter codes. Anything in `mkjs.py` wins over it. |
| `faces.py` | The base shapes `mkjs.py` builds on. |
| `sheet.py` | `sheet.py "Kant\|Hume"` makes `sheet.png` to look at. Prints page errors, so `[]` is good. |
| `cmp.py` | Lists whose drawing changed, and **writes the new code into the quiz's index.html**. |
| `beforeafter.py` | `beforeafter.py "Sheet name" "Kant\|Hume"` makes a picture of each person's first portrait beside the current one. |
| `samples.py go` | Remakes the ten sample cards on the quiz's start page. Needs the server below. |
| `smoke.py` | Runs through the survey quiz. Good result: a name and a line of text, then `['none', 10] []`. Needs the server. |
| `allpdf.py` | Makes "All portraits.pdf" from the quiz's index.html. |
| `fonts/` | Alegreya Sans, for the sample cards. Its licence is `OFL.txt`. |
| `still-to-redraw.txt` | Everyone who still has the plain hair of the first drawings, and why. |
| `invented.txt` | Whose face is invented, or shown only by custom. Change it whenever you redraw one of them. |

## Drawing someone

1. **Find a picture.** Ask Wikipedia for up to 20 at once: `https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageimages&piprop=thumbnail&pithumbsize=500&pilicense=any&pilimit=50&redirects=1&titles=A|B|C`. Open each image address without the `?utm…` part. Wait 2 seconds between them, or Wikipedia answers "Too many requests". Check that the picture really is of that person. Only look: never save photos into the repository.
2. **Add a line** to `mkjs.py`, just above `'Diogenes':dict(`. The name is the `"n"` key in `philosophers.json`. A few use another key: Nagarjuna, Mill, Beauvoir, Wittgenstein, Žižek. For example:
   `'Boole':dict(bg='#a3543a',skin='l',hair='boole',hc='#3a2e26',wear='emerson',wc='#3a3640',brow='#3a2e26',thick=True,look=-3,mouth='stern'),`
3. **New hair, hats, beards or clothes** are lines like `if(hair==='boole')s+=P("M…",hc)`. The face is a 400 × 400 drawing with the eyes near y=170 and the chin near y=283. Add hair above `if(hair==='thinslick')`, clothes above `if(wear==='rousseau')`, beards above `if(beard==='brush')` and hats above `if(hat==='panama')`.
4. **Look at it** with `mkjs.py` and then `sheet.py`, and fix what's off.

Options: `bg`, `skin` (l m t d n k e f, light to dark, not in strict order), `hair`/`hc`, `beard`/`bc`, `hat`/`hatc`, `wear`/`wc`, `shirt`, `cravat`, `tiep` (stripe, dots, leaf, open, bow), `tex` (tweed), `specs` (round, rect, oval, thin) with `wire` and `frame`, `o1` (rimless, pince, aviator, oversize, brow, low), `eyes`, `look` (both pupils to one side; with `look2`, `look` moves only the eye on the left of the picture and `look2` the other, as for Sartre), `brow`, `thick`, `lids`, `aged` (1 or 2), `rosy`, `stick` (big ears), `long`, `wide`, `square`, `fem`, `mouth` (flat, smile, thin, wry, stern, pout, teeth, full), `smoke`, `extra`, `halo`, `hl` (a colour for the lines on dark hair, for the `quiff`, `colling`, `comte`, `bradh`, `cooperh`, `chis`, `kelsen` and `hayek` hair).

Traps: `two()` draws a shape and its mirror image, so give it absolute coordinates only. Lower-case path letters leave stray lines. `shade(dark colour, more than 1.3)` comes out nearly white, so use a plain colour instead.

## Putting it live

1. `git pull --autostash`.
2. Run `mkjs.py`, then `cmp.py`. Only the people you meant to change should be listed.
3. Run `beforeafter.py`, and look at the picture.
4. In the top folder, run `python3 -m http.server 8765 --bind 127.0.0.1`. In another window, run `samples.py go` and `smoke.py`. Then stop the server.
5. Run `checks/scan-sensitive.sh` from the top folder. It must say `clean`.
6. Commit this folder, `index.html` and `samples/` together, and open a pull request with the before-and-after picture.
7. Take the names you've done off `still-to-redraw.txt`.

If the live page stays on an old version after a merge, push an empty commit.

## Portraits that could be better

- **Ancient and medieval figures** follow the bust, icon, manuscript, statue or later painting that usually stands for them. Where there is none, the face is a plausible one for their time and place, and the name is in `invented.txt`. If a real likeness turns up, redraw them and take the name off.
- **Mary Astell, Anne Conway, Alexander Baumgarten and Anton Wilhelm Amo** are invented: no real portrait of them was found. Wikipedia's pictures for Astell come from other books and paintings. Mandeville follows a painting that may not be him.
- Eighty-four modern people still have the plain hair of the first drawings. They're in `still-to-redraw.txt`, with what each group is waiting for.
- About forty modern people have no portrait, only an emoji, because no photo was found.
