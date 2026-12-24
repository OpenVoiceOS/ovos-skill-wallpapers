# ovos-skill-wallpapers

An OpenVoiceOS skill that gets pictures from wallhaven.cc, shows them and sends them out as wallpaper.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | The whole skill: `get_wallpapers` and `WallpapersSkill` |
| `locale/<lang>/` | `.intent`, `.dialog`, `.voc`, `query.blacklist`, `query.entity`, `skill.json` |
| `settingsmeta.json` | Settings interface fields. `__init__.py` reads none of them |
| `pyproject.toml` | Metadata, dependencies, the `opm.skill` entry point, the `test` extra |
| `version.py` | Version, written by the release workflows. Do not edit it |
| `test/unittests/` | Import, locale and empty-fetch tests |
| `test/end2end/` | Intent routing tests with ovoscope, and the golden utterances |
| `docs/` | User and developer documentation, `check_examples.py` |

## Setup

The CI installs the `test` extra and the system packages `swig` and `libfann-dev` (`.github/workflows/build-tests.yml`).

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
```

## Test and lint

| Command | Workflow |
| :--- | :--- |
| `.venv/bin/pytest test/unittests` | `.github/workflows/build-tests.yml`, `coverage.yml` |
| `.venv/bin/pytest test/end2end/` | `.github/workflows/ovoscope.yml` |
| `ruff check .` | `.github/workflows/lint.yml` |
| `python3 docs/check_examples.py` | None. Run it after a change to the code, `locale/` or the docs |

## Rules that tests or workflows enforce

- The only slot in an `.intent` file is `{query}` (`test/unittests/test_locale.py`).
- `.intent` and `.dialog` base names use only `a-z`, `0-9` and `_`. Two locale folders do not differ only in case (same file).
- `locale/en-US/query.blacklist` holds `that`, `this`, `it` and `that one` (same file).
- Each row of `golden_utterances_en-US.jsonl` names a shipped en-US intent file (`test/end2end/test_golden_labels_are_registered.py`).
- A gated intent does not match in a session without the `SlideShow` context (`test/end2end/test_slideshow_context_gate.py`).
- A search that gets nothing keeps the last picture list and speaks `no_more_pictures` (`test/unittests/test_empty_fetch*.py`).
- The routing rate of the checks in `test/end2end/` is at least 0.85 (`ovoscope_min_routing_rate` in `pyproject.toml`). The rate counts each expected-route check, and each negative check that an intent claims. A missed routing check skips its test.
- The `en-US` locale must exist (`.github/workflows/skill-check.yml`).
