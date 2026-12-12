# Figures

Fourteen support graphics explain the Personal Accelerator: the method, the scoring, the levels, a worked example, privacy, tooling, support and the learning-resource market. They follow the BHIL Brand Guidelines v1.0 register on a white ground. Each title states the finding, not the chart type.

| ID | Finding | Covers | File | Drawn from |
| --- | --- | --- | --- | --- |
| SG01 | Seven phases, eleven prompts, and four stops for a person | The method | `SG01_method` | `data/canon.json` |
| SG02 | Seven questions score a task, and two of them are measured | Scoring: the rubric | `SG02_scoring-rubric` | `data/canon.json` |
| SG03 | Four bands, and five gates that can only lower a result | Scoring: bands and gates | `SG03_bands-and-gates` | `data/canon.json` |
| SG04 | Four levels, each with its own tools and its own package | The levels | `SG04_four-levels` | `data/canon.json` |
| SG05 | The level comes from the work. Self-rating never counts. | Placement | `SG05_placement` | `examples/maya-placement.json` |
| SG06 | Ten tasks in, one 10X candidate out, two held back by gates | Worked example | `SG06_worked-example` | `examples/maya-tasks.csv` |
| SG07 | Five tags say how much weight a claim can bear | Evidence | `SG07_evidence-tags` | `data/canon.json` |
| SG08 | It reads what you approve, and five things never happen | Privacy | `SG08_privacy` | Hand-written |
| SG09 | Twelve rungs of tooling. Stop at the first one that works. | Tools | `SG09_tool-ladder` | Hand-written, level names from the canon |
| SG10 | One package, ten sections, sized to the level | The package | `SG10_package` | `data/canon.json` |
| SG11 | Four ways in, from one prompt to the full skill | Getting started | `SG11_ways-in` | Hand-written |
| SG12 | Every thirty days: compare, retire, and compound one lesson | Sustain | `SG12_re-audit-loop` | Day counts from the canon |
| SG13 | Five kinds of problem, and where each one goes | Support | `SG13_support-routing` | Hand-written |
| SG14 | Three free vendor academies lead, and none of them is neutral | Resource library | `SG14_quadra-quadrant` | The score tables in `docs/resources/quadra-report.md` |

## Where each figure is used

| Figure | README | Documentation pages |
| --- | --- | --- |
| SG01 | The method | Home, The method, The prompt set |
| SG02 | How a task is scored | Scoring rubric |
| SG03 | How a task is scored | The method, Scoring rubric |
| SG04 | The four levels | The four levels |
| SG05 | The four levels | The method, worked example folder |
| SG06 | A worked example | Analysis tools, Example package, worked example folder |
| SG07 | Privacy | Evidence tiers |
| SG08 | Privacy | Privacy and guardrails |
| SG09 | The method | The method, Second brain |
| SG10 | What you get | Home, The method |
| SG11 | Start here | Getting started |
| SG12 | The method | The method |
| SG13 | Getting help | Support, and `SUPPORT.md` |
| SG14 | Learning resources | Learning resources, Resource library, QUADRA report |

The validator fails if a figure has no SVG pair, is missing from the table above, or is not used on any page.

## The promo film

| File | What it is |
| --- | --- |
| `docs/assets/promo/personal-accelerator-promo.gif` | A 35-second silent cut, 1280 by 720 at 10 frames a second. It plays at the top of the README and the home page. |
| `docs/assets/promo/BHIL_Personal_Accelerator_Promo_Short.mp4` | The same 35-second cut at 1920 by 1080 with the score. |
| `docs/assets/promo/BHIL_Personal_Accelerator_Promo.mp4` | The full film: 2 minutes 15 seconds, 1920 by 1080, with the score. No voiceover. |

The film follows the same register as the figures, with navy and paper scenes alternating. Every task, score and level on screen comes from the synthetic worked example, and a strip on every scene says so. It shows the design of the method. It is not a recording of the skill running. The film is built outside this repository, so after a rules change that moves the worked example it has to be rendered again by hand.

## Files

- `docs/assets/figures/png/` holds 1520 by 920 pixel PNGs, twice the size of the 760 by 460 canvas. Use these in slides and in Markdown.
- `docs/assets/figures/svg/` holds the source vectors with the three brand fonts embedded.
- `docs/assets/figures/src/support_graphics.py` regenerates all fourteen.

## Register

- White ground, square corners, hairlines, no shadows
- Terminal Navy `#0D1B2E` for the strongest state: Automate, Expert, VERIFIED, the locked rules
- BH Blue 2 `#2E80B0` for the system and for Build
- Copper `#D97757` for anything a person owns: approval stops, Keep human, the self-rating, the lesson chosen at re-audit, private security reports
- Stone `#6B6258` for captions and unchecked evidence
- Paper 3 `#F3F3F0` for summary strips
- Newsreader for the title (the finding) and the italic dek; IBM Plex Sans for labels; IBM Plex Mono for the eyebrow, codes and source line
- Frame: chevron and `FIG. NN · SECTION`, title, dek, plot, hairline, source line, tagline. The BHIL badge is not redrawn.

## Regenerating

The figure generator is the one script in this repository that is not stdlib-only. It needs the three fonts from npm, Python Playwright and Chrome. It is a development tool and no gate depends on running it.

```bash
cd docs/assets/figures/src
npm i @fontsource/newsreader @fontsource/ibm-plex-sans @fontsource/ibm-plex-mono
python3 support_graphics.py            # all fourteen
python3 support_graphics.py SG02 SG03  # only these
```

Output lands in `docs/assets/figures/src/out/`, which git ignores. Look at the PNGs, then copy the PNG and SVG files up one level when you are happy with them.

## Keeping figures and rules in step

Ten figures read the canon or the worked example when they are generated, so the numbers on them cannot be typed wrong. They are still images: after a change, someone has to run the generator and commit the result.

| Change | Figures to regenerate | Also check by eye |
| --- | --- | --- |
| A weight changes | SG02, SG06 | The formula strip on SG02 |
| A band or a gate changes | SG03, SG06 | Gate wording on SG03 is hand-written |
| A level, its tools or its cap changes | SG04, SG10 | The one-line aim per level on SG04 is hand-written |
| A prompt, a phase or an approval stop changes | SG01 | The locked-rules tags on SG01 |
| An evidence tier changes | SG07, SG05 | |
| The worked example changes | SG05, SG06 | The title of SG06 counts candidates and gates from the data |
| The re-audit cadence changes | SG12 | |
| The consent rules or the tools' behaviour change | SG08 | Hand-written: edit the lists in the script |
| A tool rung is added or renamed | SG09 | Hand-written |
| Install paths or issue forms change | SG11, SG13 | Hand-written |
| The QUADRA score tables change | SG14 | The title names the finding, so reread it |
| The canon version or status changes | SG01 to SG13 | The source line on every figure carries the version |

## Using the figures elsewhere

The figures are CC BY 4.0, like the rest of the content. The fonts embedded in the SVG files (Newsreader, IBM Plex Sans, IBM Plex Mono) are published under the SIL Open Font License 1.1 and stay under that licence. Suggested credit: BHIL Personal Accelerator, Barry Hurd Intelligence Lab, CC BY 4.0.
