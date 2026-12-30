# Helping with the quiz

This repository is the only up-to-date copy of the quiz. Make every change here. You don't need any particular account or AI tool, only GitHub.

## Three ways to help

- **Report a mistake.** Open an [issue](https://github.com/matterdump/philquiz/issues) and say which philosopher and question it's about, what's wrong, and where the right answer comes from. Corrections from people who know a philosopher's work are the most useful thing you can send.
- **Suggest a change.** Fork the repository, make the change, and open a pull request. Say what changed and why, and add a picture if it changes how anything looks.
- **Work on it directly.** If you've been added as a collaborator, pull first, then push to a branch and open a pull request. Anything on `main` is public within a minute or two.

If you use an AI tool, point it at this file first. Check what it writes, because it can be confidently wrong about philosophers.

## Before you send a change

1. Run the quiz on your own computer (see the README) and go through it once. Try a phone width and dark mode.
2. Run `checks/scan-sensitive.sh`. It must say `clean`. It looks for private details that shouldn't be public.

## Where things are

| To change | Look in |
|---|---|
| A philosopher or their answers | `philosophers.json`, one line each |
| Their extra answers for the survey quiz | `philpapers.json` |
| The sources for their answers | `tools/answers/sources.md` (57 major figures so far) |
| The first quiz's questions | `index.html`, search for `let QS=[` |
| The survey quiz's questions | `index.html`, search for `const PQS=[` |
| The list of traditions | `index.html`, search for `...TRF]=` |
| The matching | `index.html`, between `/*CORE*/` and `/*END*/` |
| A test of the matching, to run before and after changing it | `tools/answers/test-matching.py` |
| The results card's styles and backgrounds | `index.html`, search for `const SKINS=` and `const MOTIF=` |
| "How this works" | `index.html`, search for `id="about"` |
| A portrait | `tools/portraits/`, never `index.html` |

### How a philosopher is stored

- `n` is the name everything is stored under. `f` is the full name to show, if it's different.
- `t` is their main tradition, numbered from 0 in the list of traditions. `b` lists any others.
- `g` is 1 for major figures. `l` means living. `u` means nobody has confirmed their answers.
- `i` is their emoji, how it moves, any extras, and the line under a match.
- `a` is their answers, one for each of the 50 entries in `QS`, in the same order. **Never reorder or delete a question,** or everyone's answers will be read wrongly. Ten are hidden from the quiz but keep their places.

Each answer is the number of the option, then a letter for where it came from. `-` means no answer, and `12c` means both 1 and 2.

| Letter | Where the answer came from |
|---|---|
| `a` | Their school's usual view |
| `b` | Inferred from their work |
| `c` | Stated in their work |
| `d` | Their own public answer |
| `e` | A guess |
| `f` | Their work as an AI remembers it, not checked |

## Rules for answers

- **Never present a guess as someone's view.** Use `d` only for a person's own public answer, and `c` only for something they said in their work. Give the source in your pull request.
- This matters most for living people. For anything you can't source, leave `-`.
- People with unconfirmed answers (`u`) count for much less in the matching and stay out of the traditions. Remove the `u` only when their answers have sources.
- Don't collect PhilPapers profile pages in bulk. That needs the editors' written permission.

## Rules for how it behaves

- It moves on only when you press Next. Back and "None of these, or not sure" are always there, and swiping back goes to the last question.
- Survey results show only after you've answered, so they don't steer you.
- You can't swap your match. Getting who you get is part of the fun.
- Keep "How this works" honest and up to date with any change to the matching or the answers.

## Rules for the results card

- Five styles, each with its own background: Night (constellations), Sunshine (sunrise), Bubblegum (the philosopher's emoji), Ocean (ripples) and Marble (geometry). Bubblegum is the default.
- No words in the backgrounds, and no scores.
- The closest philosopher goes at the top, then the top five and the traditions, then the quiz's address in large type.
- The survey card is called "My PhilPapers Survey Wrapped" and has "My hottest take", the answer that the fewest philosophers share.

## Rules for portraits

Every major figure and living philosopher has a flat-colour cartoon. How to draw one is in `tools/portraits/README.md`.

- **A real likeness.** Hair shape and face shape come first.
- **Everyone in the same style:** the same simple head, dot eyes and nose. Nobody should look more realistic than the rest.
- No lips that look like lipstick, and no harsh white lines on dark hair.
- **Smoking only for people famous for it.** There are eleven: Russell, Sartre, Althusser and Derrida (pipes); Freud, Lacan and Marcuse (cigars); Camus, Barthes, Baudrillard and Arendt (cigarettes). Don't add others.
- Look at photos, but never copy one into this repository.

## Rules for writing

Plain, short and easy to read aloud. The line under a match is a paraphrase unless it's in quotation marks, so check any real quotation against its source.
