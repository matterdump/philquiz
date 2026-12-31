# Which philosopher are you?

Two philosophy quizzes on one page. Answer as yourself, and see which philosophers you're closest to.

- **Which philosopher are you?** 20 questions, with the option to go on to 40.
- **The PhilPapers Survey quiz.** The survey's 40 main questions, with the option to go on to all 100, reworded in plain language. After each answer you see how philosophers answered it.

At the end you get your closest philosopher, your nearest traditions, who's furthest from you, and a picture to save or share. Your answers stay in your browser.

**Take the quiz:** https://matterdump.github.io/philquiz/

**Its companion map:** [The Philosomap](https://matterdump.github.io/philosomap/), in the [philosomap](https://github.com/matterdump/philosomap) repository. The two pages link to each other.

**Want to help?** Read [CONTRIBUTING.md](CONTRIBUTING.md).

This repository is the only up-to-date copy of the quiz. Copies anywhere else are old.

## How far to trust it

There are 1,537 philosophers in the quiz: 497 major figures, 546 other living philosophers and 494 others.

- **Past philosophers:** the answers are an AI's reading of their work, and no specialist has checked them. Well over half are only the usual view of the person's school.
- **189 living philosophers** have answers they made public or stated clearly in print.
- **377 living philosophers, and Jonathan Lear, who died in 2025, are marked "mostly guesses".** Nobody has confirmed their answers. Don't quote them as anyone's real opinion.

The quiz page says more under "How this works, and how far to trust it". The quiz isn't connected with PhilPapers.

## What's in this repository

| File or folder | What it holds |
|---|---|
| `index.html` | The quiz: page, questions, matching, results card and portrait drawings. |
| `philosophers.json` | Every philosopher and their answers. |
| `philpapers.json` | Extra answers for the survey quiz, for 159 of them. |
| `samples/` | The sample results cards on the start page. |
| `art.js` | Animated pictures for the answers. Switched off for now. |
| `tools/portraits/` | The scripts that draw the portraits. See its README. |
| `tools/answers/` | The sources for the answers that have been looked up, and a test of the matching. |
| `checks/` | `scan-sensitive.sh`: run it before every commit. `proposed.sh`: lists the changes that visitors have proposed to the map. |
| `LICENSE.md`, `LICENSES/` | What others may do with the quiz. |

There's nothing to install or build. To try it on your own computer, run `python3 -m http.server 8765 --bind 127.0.0.1` in this folder and open http://127.0.0.1:8765/. Opening `index.html` directly won't work, because the page has to load the two data files.

GitHub Pages republishes from `main` by itself, usually within a minute or two.

## Who made it

Brendan Lin, with Claude, an AI. Questions or corrections: [matterdump.substack.com](https://matterdump.substack.com).

Many of the questions come from the [2020 PhilPapers Survey](https://survey2020.philpeople.org/) by David Bourget and David Chalmers, reworded.

## Licence

The code is under the [MIT licence](LICENSES/MIT.txt). The words, drawings and data are under [CC BY-NC-SA 4.0](LICENSES/CC-BY-NC-SA-4.0.txt): share and adapt them with credit, not commercially, and under the same licence. [LICENSE.md](LICENSE.md) has the details and what isn't covered.
