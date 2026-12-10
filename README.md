# Boolean Search Expression Validator

**GOVIND AI LABS — Govind Singh Kushwah**

Validate a bounded Boolean expression grammar with quoted terms, parentheses and explicit AND OR NOT operators; no search execution or personal data.

## Quick start

Python 3.10+; no external packages or network calls.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Example input and output

See `examples/input.json` and `examples/output.json`. The CLI reads a JSON file and emits JSON; malformed input exits 2.

## Verified execution

9 local unit tests passed; CLI output matched the expected synthetic example. Malformed JSON exits 2. Remote CI not yet run. See TEST_REPORT.txt.

## Scope and limitations

Offline educational utility using fictional input only. Not a production service, autonomous AI agent or live integration. No external service access, candidate decisions or real data. The checkpoint checker, where applicable, detects inconsistency rather than authenticating logs; lexical patterns and identifiers are not comprehensive privacy or identity guarantees.

## Research context and attribution

- [ITRecruitersachin/X-Ray-Search-Master](https://github.com/ITRecruitersachin/X-Ray-Search-Master) — root license metadata: MIT.
- [Sanjana2812/Boolean-Sourcing-Reference-Library](https://github.com/Sanjana2812/Boolean-Sourcing-Reference-Library) — root license metadata: unreported.
- [ohsusannamarie/talent-sourcing-toolkit](https://github.com/ohsusannamarie/talent-sourcing-toolkit) — root license metadata: NOASSERTION.
- [VicenteBarrientos/resumex-sourcing-copilot](https://github.com/VicenteBarrientos/resumex-sourcing-copilot) — root license metadata: unreported.
- [darsaveli/advanced-github-sourcing](https://github.com/darsaveli/advanced-github-sourcing) — root license metadata: unreported.

Independently written with AI assistance; no upstream source code, models, data or assets copied or bundled. Upstream licenses remain with their respective owners. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
