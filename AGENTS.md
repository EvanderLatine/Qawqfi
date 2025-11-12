# Repository Guidelines

## Project Structure & Module Organization
`qawafi_server/` hosts the Django project: `qawafi_server/` for settings, `qawafi_api/` for REST endpoints, and `bait_analysis.py` plus `_meters.py` for poems logic. The bundled `Arabic_Diacritization/` package wraps the upstream CBHG diacritizer so legacy imports keep working. Deep-learning checkpoints land in `deep-learning-models/` once you extract `deep-learning-models.zip`. Use `media/` for uploaded assets, `Notebooks/` for research experiments, and `Bohour_iOS/` for the mobile client so web and app artifacts stay isolated.

## Build, Test, and Development Commands
- `python3.10 -m venv .venv310 && source .venv310/bin/activate`: create the supported interpreter (TensorFlow builds expect 3.10).
- `pip install -r qawafi_server/qawafi_server_requirements.txt`: install Django, TF, Torch, tkseem, Black, and isort.
- `PYTHONPATH=$(pwd) python qawafi_server/manage.py migrate`: run database migrations against the bundled SQLite.
- `QAWAFI_SKIP_ANALYZER=1 QAWAFI_USE_CBHGS=0 PYTHONPATH=$(pwd) python qawafi_server/manage.py runserver 0.0.0.0:8000`: boot the API without loading heavy analyzers while models are missing.
- `PYTHONPATH=$(pwd) python qawafi_server/manage.py test qawafi_api`: execute server tests; increase verbosity when debugging.

## Coding Style & Naming Conventions
Format Python with `black qawafi_server` (line length 88) and `isort qawafi_server`. Modules are `snake_case.py`; Django apps and Analyzer helpers use UpperCamelCase classes and `analyze_<noun>` style functions. Constants for meters, vocab or paths are ALL_CAPS and live near their consumers. Keep Arabic strings in fixtures or docstrings, but prefer ASCII identifiers to avoid encoding glitches.

## Testing Guidelines
Unit tests live in `qawafi_api/tests.py` or close to the module they cover. Use `django.test.TestCase` subclasses, name methods `test_<condition>`, and include both happy-path and malformed-payload cases. When a test depends on deep-learning assets, guard it with `@skipUnless(os.getenv("DEEP_MODELS"))` or similar and document sample inputs in fixtures. Aim to cover new analyzer branches and serializer validations before opening a PR.

## Commit & Pull Request Guidelines
Match the existing log style: short, imperative messages such as `refactor code and fix some bugs`. A PR description should summarize problem, approach, migration/model updates, and verification commands (`test`, `runserver`, curl sample). Attach screenshots for UI/iOS changes and list any external files needed (e.g., `deep-learning-models.zip`). Tag reviewers once CI passes and mention blockers like missing Google Drive access so they can assist.

## Model Assets & Env Flags
`BaitAnalysis` downloads `deep-learning-models.zip` from Google Drive (ID `1P8t7wfjxgLSSdVA9fZ5UYHq9iQ6bkz9G`). If the download is unavailable, set `QAWAFI_SKIP_ANALYZER=1` to keep the server bootable and use `QAWAFI_USE_CBHGS=0` to bypass CBHG initialization. After placing the extracted folder at repo root, remove those flags and restart to enable meter, era, and theme predictions.
