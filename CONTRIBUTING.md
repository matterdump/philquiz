# Helping with the quiz

This repository is the only up-to-date copy of the quiz. Make every change here. You don't need any particular account or AI tool, only GitHub.

## Three ways to help

- **Report a mistake.** Open an [issue](https://github.com/matterdump/philquiz/issues) and say which philosopher and question it's about, what's wrong, and where the right answer comes from. Corrections from people who know a philosopher's work are the most useful thing you can send.
- **Suggest a change.** Fork the repository, make the change, and open a pull request. Say what changed and why, and add a picture if it changes how anything looks.
- **Work on it directly.** If you've been added as a collaborator, pull first, then push to a branch and open a pull request. Anything on `main` is public within a minute or two.

**What the quiz needs most is better answers.** For the 497 major figures, on the 40 questions asked, about 27% of the answers come from the person's own work, 33% are only their school's usual view, and 40% are blank.

If you use an AI tool, point it at this file first. Check what it writes, because it can be confidently wrong about philosophers.

## Your rights and ours

- Whatever you send is shared under the same licences as the rest: MIT for code, and CC BY-NC-SA 4.0 for words, drawings and data (see [LICENSE.md](LICENSE.md)).
- **You keep the rights to your work.** By sending it, you also give the owner, Brendan Lin, permanent permission to use it commercially, for example in a paid version or a poster for sale, and to release it under a different licence later, without asking you again.
- Only send work that's yours to share.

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
| The map of dots | `index.html`, search for `// the field of dots` |
| The results card's styles and backgrounds | `index.html`, search for `const SKINS=` and `const MOTIF=` |
| "How this works" | `index.html`, search for `id="about"` |
| A portrait | `tools/portraits/`, never `index.html` |

### How a philosopher is stored

- `n` is the name everything is stored under. `f` is the full name to show, if it's different.
- `t` is their main tradition, numbered from 0 in the list of traditions. `b` lists any others.
- `g` is 1 for major figures. `l` means living. `u` means nobody has confirmed their answers.
- `i` is their emoji, how it moves, any extras, and the line under a match.
- `a` is their answers, one for each of the 50 entries in `QS`, in the same order. **Never reorder or delete a question,** or everyone's answers will be read wrongly. Ten are hidden from the quiz but keep their places (see below).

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

- `tools/answers/sources.md` lists 363 answers with their sources. Only the 106 marked "Checked" were compared with the Stanford Encyclopedia. The rest are from what an AI knows of the books, so check those first.

## Rules for questions

- Good questions split people, including some that philosophers fight over. The first to go should be ones that are too specialised, or that nearly everyone answers the same way.
- The first quiz asks 20 questions, then 20 more. Ten others are hidden and listed in `const DROP`: whether classical logic is the one correct logic, whether we can know the outside world, what truth is, reasonable disagreement, the aim of philosophy, how much philosophers know, change and permanence, innate ideas, whether everything has a reason, and what makes you the same person over time.
- Everyone gets the same questions in the same order. Choosing each question from the earlier answers was considered and dropped.
- No extra rounds to tell apart people in the same school. One was tried for the utilitarians, added little, and was taken out.

## Rules for the matching

- **Closest to you:** the score is halfway between plain weighted agreement and a version that treats every answer as odds. A school's usual view counts as likely, not certain, and a blank is filled by how the person's school tends to answer.
- **Don't blank out the answers that are only a school's view.** When that was tried in a simulation, thinly documented philosophers almost never came up.
- **How sure someone is:** the bar runs from 0 to 100 and starts at 50, where it changes nothing. In the odds half it sets how likely the answer isn't their settled view (80% for a guess, 25% in the middle, 5% when certain). In the agreement half, and for "Furthest from you", it sets the weight (half, 1, double). Stronger settings gave more variety but found the right person less often when people's sureness had nothing to do with their real views.
- **Furthest from you:** ranks people by how opposed their answers are (`const APART`). How far apart two answers are is an AI's judgement, so corrections are welcome.
- Run `python3 tools/answers/test-matching.py` before and after any change to the matching, and put both results in the pull request. It shows how often the quiz finds the right person, and how varied the first places are.

## Rules for how it behaves

- It moves on only when you press Next. Back and "None of these, or not sure" are always there, and swiping back goes to the last question.
- Going back never loses an answer, even one picked without pressing Next. The exception is changing an answer from the results, where the button says Cancel.
- The "How sure are you?" bar is on every question and never has to be touched: it starts in the middle, and Next works without it. On a phone it takes no more height than the box it replaced, so Next stays within reach. It rests when the answer is "None of these, or not sure".
- Survey results show only after you've answered, so they don't steer you.
- You can't swap your match. Getting who you get is part of the fun.
- On the results page and on both cards, the buttons go Major figures, Living, Everyone.
- The map of dots can be dragged, and zoomed with the wheel, a pinch or its buttons. It leans a little after the mouse, and zooms in a little on a dot you point at or tap. It must never stop someone scrolling the page: the wheel zooms in only when the page is at its top, and one finger moves the map up or down only once it's zoomed in. People who ask for less motion don't get the leaning or the zoom on pointing.
- Pointing at a dot shows a small card, and clicking or tapping it shows a bigger one with a large portrait. A card never covers its own dot, and on a wide screen its words are the same size as the page's normal text, or bigger.
- Keep "How this works" honest and up to date with any change to the matching or the answers.

## Rules for the results card

- Five styles, each with its own background: Night (constellations), Sunshine (sunrise), Bubblegum (the philosopher's emoji), Ocean (ripples) and Marble (geometry). Bubblegum is the default.
- No words in the backgrounds, and no scores.
- The closest philosopher goes at the top, then the top five and the traditions, then the quiz's address in large type.
- Both cards come in three versions: Major figures, Living and Everyone.
- The first quiz's card is called "My Philosophy Wrapped".
- The survey card is called "My PhilPapers Survey Wrapped" and has "My hottest take", the answer that the fewest philosophers share.

## Rules for emoji

An emoji stands for the person's idea and shouldn't insult them. Two that look rude are deliberate: Frankfurt's, because he wrote *On Bullshit*, and Shiffrin's, because she writes about lying.

## Rules for portraits

Nearly everyone has a flat-colour cartoon. How to draw one is in `tools/portraits/README.md`.

- **A real likeness.** Hair shape and face shape come first.
- **Nobody recorded their face?** Use the bust, icon or picture that usually stands for them. If there is none, draw a plausible person of their time and place, and add the name to `tools/portraits/invented.txt`.
- **Everyone in the same style:** the same simple head, dot eyes and nose. Nobody should look more realistic than the rest.
- No lips that look like lipstick, and no harsh white lines on dark hair.
- **Smoking only for people famous for it.** There are eleven: Russell, Sartre, Althusser and Derrida (pipes); Freud, Lacan and Marcuse (cigars); Camus, Barthes, Baudrillard and Arendt (cigarettes). Don't add others.
- Look at photos, but never copy one into this repository.

## Rules for writing

Plain, short and easy to read aloud. The line under a match is a paraphrase unless it's in quotation marks, so check any real quotation against its source.
