# car-package Specification

## Purpose

How Rulla for the car is built and released. What the app does: `openspec/specs/` of `emilwojcik93/nordjar`.

## Requirements

### Requirement: One source
The package SHALL be built from `emilwojcik93/nordjar` at the tag in `nordjar.version`.

#### Scenario: A release
- **WHEN** the tag `v<version>` is pushed and `films.conf` of that source has this version
- **THEN** the release has the `.vbf`, its checksum and the symbols file, and `spappstore.json` names them

### Requirement: A new release of the source
Each day a workflow SHALL look for a new stable release of `nordjar`. A new version of Rulla that builds and passes all tests SHALL become a pre-release. If it fails, the workflow SHALL open or update one issue.

#### Scenario: A pre-release
- **WHEN** the workflow releases a version by itself
- **THEN** `spappstore.json` of the branch `beta` names it, and that of `main` stays as it is until a person runs the release by hand
