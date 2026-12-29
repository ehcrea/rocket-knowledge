# Rocket Knowledge

An interactive guide to rockets in English, Turkish, Dutch and German: https://rocket.ehcrea.com/
Sister sites: [Ship Knowledge](https://ship.ehcrea.com/) and [Aircraft Knowledge](https://aircraft.ehcrea.com/). The plan is in [docs/PLAN.md](docs/PLAN.md).

## How it is put together

| Source | Becomes |
|---|---|
| `design/project/Main.dc.html`: the page, its logic and texts | `app.js`, `index.html`, `tr/`, `nl/`, `de/`, `sw.js`, `sitemap.xml` (`tools/build.py`) |
| `tools/phys.js`: the numbers of our rocket and the formulas | a block in the page; the lessons, drawings and tests use it too |
| `tools/drawings/*.py`: one file for each rocket and each lesson | `draw/*.js`, fetched when a page needs them |
| `tools/m3d/`: the 3D viewer and the models | `models/*.js`, fetched when a model is opened |
| `tools/game/`: the flight up (`ascent.js`), the way back and docking (`back.js`), the landing on the Moon (`moon.js`) and the exercises (`launch.js`, `launch.css`) | a block in the page, and `game/launch.js`, fetched when an exercise is opened |
| `tools/pics.mjs`: takes the small pictures on the cards from the site itself (server on port 8767, Google Chrome) | `pics/*.webp` |
| `tools/voice.mjs`, `tools/voice.json`: the recordings for “Read to me” in the History, made with ElevenLabs. After changing a text of a moment, record that moment again (the file explains how) | `voice/<language>/*.mp3` |
| `tools/i18n/*.tsv`: the translations | `lang/*.js`; a page loads only its own language |

Do not edit the files on the right. Needs Python 3 and Node, no packages.

    tools/all.sh                        # regenerate everything
    node --test tools/tests/*.mjs       # check it
    python3 -m http.server 8767         # look at it: http://localhost:8767
    python3 tools/make_icons.py         # icons and link picture (Google Chrome, macOS)

## Rules that keep it working

- **Text:** write English in the template, in the data tables or in `t('…')`. `tools/i18n/missing.py` lists what has no translation; `add.py` adds a batch. Changing an English text drops its translations.
- **Numbers:** a number in a text or drawing comes from `phys.js` or has a source, and has a test.
- **The Rocket builder** (`#build`) works everything out with `PHYS.build` in `phys.js`, and flies each design with `ASCENT.verdict` to see whether it reaches orbit; its address holds the design.
- **The Orbit lab** (`#orbit`, `#orbit/push`) moves everything with `PHYS.coast`, `push` and `orbit`; `tools/tests/orbit.test.mjs` checks these against small steps.
- **The Nozzle lab** (`#nozzle`) works out the thrust with `PHYS.bell`; its goals are in `NOZ_GOALS`.
- **A lesson** has steps, questions, a story, formulas, a calculator, words and sources, and each picture twice: wide (1000 × 440) and upright for phones (500 × 560).
- **An animation** ends in the resting position, so that with reduced motion each step shows its end.
- **A rocket** is drawn lying down, in metres above the nozzle ends, the same metres as its 3D model.
- **A moment in the history** is one line in `HISTORY` (id, period, year shown, year for sorting, title, text, note, link, sources) and one picture in `tools/drawings/history.py`.
- **A rocket in the line-up** is one row and one drawing in `tools/drawings/world.py`; the timeline uses the same rows.
- **A "Why?" in a flight** is one entry in `NOTES` in `tools/game/launch.js`: when it appears, and which step of which lesson it shows.
- **Limits:** principles and history only. No recipes, mixing ratios or building instructions.

## Licence

Code: MIT. Texts, drawings and models: CC BY-NC-ND 4.0. Fonts: SIL Open Font License. See [LICENSE](LICENSE).
