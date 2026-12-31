# Context for an AI agent

## Goal

This repository releases Rulla, the car app for films. It has no copy of the source. It builds `emilwojcik93/nordjar` at the tag in `nordjar.version` with `build.py --films`.

## Map

| Place | Content |
|---|---|
| `nordjar.version` | the tag of `nordjar`, `vN.N.N` |
| `.github/workflows/build.yml` | checks out that tag, tests Rulla, makes the package |
| `.github/workflows/release.yml` | release and `spappstore.json` |
| `.github/workflows/follow.yml` | each day: a new release of `nordjar` |
| `ci/index.py` | writes `spappstore.json` (the same file as in `nordjar`) |

## Build and test on a computer

    git clone --branch "$(cat nordjar.version)" https://github.com/emilwojcik93/nordjar
    cd nordjar && pip install -r requirements.txt
    python build.py package --fake && python build.py --films package --fake && FILMS=1 python tests/run.py
    python build.py --films car

## Facts that the code does not show

- The version of Rulla is `VersionName` in `films.conf` of `nordjar`. A new version needs a release of `nordjar` first.
- A change of the app is made in `nordjar`, not here.
- A tag made with the token of a workflow starts nothing. `follow.yml` thus starts `release.yml` itself.
- A pre-release is written into `spappstore.json` of the branch `beta` only (`ci/publish.sh`, test: `tests/publish_test.py`). To publish it to all, run `release.yml` by hand on its tag.

## Rules

- A tag `v<version>` needs a part `## <version>` in `CHANGELOG.md`.
- Names of tags and releases of another project are data. Check them against `vN.N.N` before use.
- Do not copy code of Homebrew (`aaayd/SPAppstore`). Its licence does not permit it.

## Method

- Make small steps, with one check for each. Write the test first where possible, see it fail, then see it pass.
- Think first and state each assumption. Write the least code. Change only what is necessary.
- For large work, give the parts to agents with roles (search, build, break, review). Two agents never write to the same files.
- An agent that did not write the code reviews it.
- Write all text in English in the style of ASD-STE100: short sentences, active voice, one term for one thing.
- Use skills and MCP servers where they help.
