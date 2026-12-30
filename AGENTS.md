# For AI tools working on this repository

Read `CONTRIBUTING.md` before changing anything, and follow its rules. For portraits, read `tools/portraits/README.md` too.

This is one of two related projects. The other is a map, the [Philosomap](https://github.com/matterdump/philosomap). They're separate repositories, and each has its own `AGENTS.md` and `CONTRIBUTING.md`. If a task touches both, read both sets, and commit to each one separately. Changes that usually do: a philosopher's name, the links between the two pages, and the badges.

- This repository is the only up-to-date copy of the quiz. Don't update, or copy from, a version anywhere else, including any hosted by an AI tool.
- Pull before you start and again before you push. Several people and tools work on this.
- The portrait code in `index.html` is generated. Change it in `tools/portraits/`.
- Everything pushed to `main` is public straight away. Run `checks/scan-sensitive.sh` before every commit. It must say `clean`.
- Many of these philosophers are living people. Never present a guess as someone's view, and say plainly what you didn't check.
