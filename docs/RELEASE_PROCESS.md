# Release Process

Each Finance Boost release is a tag `vMAJOR.MINOR.PATCH` and a GitHub release that carries four kinds of file:

| File | What it is | Who uses it |
|---|---|---|
| `finance-boost-<version>.zip` / `.tar.gz` | The whole framework: agents, policies, contracts, registers, scripts, docs | Everyone; unpack it as the framework folder |
| `fb-<version>-windows-amd64.exe` | Standalone `fb` command for Windows, no Python needed | Finance and implementation teams on Windows |
| `fb-<version>-linux-x86_64`, `fb-<version>-darwin-arm64` | The same command for Linux and macOS | Servers, CI, Mac users |
| `SHA256SUMS` | SHA-256 checksum of every file above | Anyone verifying a download |

`fb` runs the tools of an unpacked framework folder (`fb register check`, `fb test`, `fb simulate`, `fb help` for the list). It never carries its own copy of registers or policies, so a client's folder is always the one used.

## Version numbers

| Change | Version part | Examples |
|---|---|---|
| A change that can break a client's data or tools | MAJOR | A register's header changes; a contract field becomes required; a tool's arguments change |
| New capability that keeps existing data valid | MINOR | New registers, agents, workflows, country packs, tools |
| A fix with no new capability | PATCH | Wrong due-date rule, typo in a template description, a bug in a script |

The version lives in three places that must agree, and `build_release.py check` fails if they don't: `VERSION`, `scripts/fb.py` (`VERSION = "…"`) and the top section of `CHANGELOG.md`.

## Roles

| Role | Does |
|---|---|
| Release owner (Framework Owner) | Prepares the release, runs the gates, pushes the tag, checks the published files |
| Approver (Group CFO, who signs the canvases) | Approves the release notes and any MAJOR change before the tag is pushed |
| Client implementation lead | Upgrades each client folder and confirms its registers still check clean |

## How a release is built

Pushing the tag starts `.github/workflows/release.yml`. On a pull request that changes the scripts, tests, `VERSION`, `CHANGELOG.md` or the workflow, steps 1 and 2 also run, without publishing anything.


1. **Gates** (Linux): the tag must equal `v` + `VERSION`, then `python scripts/build_release.py check` must pass. That checks the version in all three places, a clean tree, the test suite, `register.py check`, `validate_repository.py`, and the 100-case simulation, and that none of these changed a tracked file.
2. **Executables** (Windows, Linux, macOS in parallel): PyInstaller builds `fb`, then each runner runs `fb --version` and `fb register check` on the built file before keeping it.
3. **Publish** (Linux): builds the zip and tar.gz from the tagged commit (`git archive`, tracked files only), writes `SHA256SUMS`, takes the notes from this version's `CHANGELOG.md` section and creates the GitHub release.

The same steps run locally with `python scripts/build_release.py check | archives | exe | sums | notes`. `exe` needs `pip install pyinstaller` and builds only for the machine it runs on.

## Release checklist

Copy this list into the release's tracking issue or PR and tick each line. A release goes out only when every line is ticked or marked "not applicable" with a reason.

### 1. Scope and approval
- [ ] Every change in the release is merged to `main` through a reviewed pull request.
- [ ] The version part (MAJOR, MINOR or PATCH) matches the table above.
- [ ] Any MAJOR change has the Approver's written approval, named in `CHANGELOG.md`.
- [ ] Any breaking contract change bumps that contract's version in `contracts/README.md`.
- [ ] Any change to policy values was made through `fb policy` and appears in `config/policy_change_log.csv`.

### 2. Version and notes
- [ ] `VERSION` holds the new version.
- [ ] `scripts/fb.py` `VERSION` matches.
- [ ] `CHANGELOG.md` has a section `## <version> — <title> (<date>)` at the top.
- [ ] The section lists every user-visible change, and who asked for it where a person decided it.
- [ ] The section has an "Impact" part: what existing clients must do, which files changed shape, and whether data needs migrating.
- [ ] The Approver has read and accepted the notes.

### 3. Registers and data
- [ ] Every CSV in `templates/registers/` has an entry in `templates/registers/registers.json` (the tests check this).
- [ ] Every register's owning agent spec names it (the tests check this).
- [ ] No register header changed, or the change is MAJOR and has a migration step in the notes.
- [ ] `fb register check` passes on the templates and seeds.
- [ ] `docs/REGISTER_CANVAS.html` is rebuilt (`fb build-canvas`) and committed.
- [ ] Seeds carry no real people, companies or contact details.

### 4. Documentation
- [ ] `README.md` quick start still works step by step on a clean folder.
- [ ] `docs/USER_GUIDE.md`, `docs/FRAMEWORK_GUIDE.md`, `docs/REPOSITORY_MAP.md` and `DEPLOYMENT.md` describe the new behaviour.
- [ ] A new design choice has an ADR row in `docs/DECISIONS.md`.
- [ ] Every file path named in the agents, orchestrators, processes and guides resolves (the tests check this).

### 5. Gates
- [ ] `python scripts/build_release.py check` prints "all gates pass" on a clean clone of `main`.
- [ ] The test count is not lower than the previous release, unless the notes explain each removal.
- [ ] The simulation shows 100 passed, 0 failed.
- [ ] `python scripts/validate_repository.py` passes, and it found no secret-bearing file.

### 6. Tag and build
- [ ] The tag is `v<version>`, on the merge commit that holds the version bump.
- [ ] The tag is pushed: `git tag v<version> && git push origin v<version>`. Another way is on the website: Releases, then Draft a new release, then create tag `v<version>` on `main` and publish. The workflow adds the files to that release.
- [ ] The pull request that changed the release tooling showed the gates and all three executable builds passing.
- [ ] The release workflow finished with every job green.
- [ ] If a job failed, the cause is fixed on `main`, and the release goes out under the next PATCH version. The tag is never moved or reused.

### 7. Verify the published release
- [ ] The release page lists the zip, tar.gz, three executables and `SHA256SUMS`.
- [ ] `SHA256SUMS` matches each downloaded file. On Windows: `certutil -hashfile fb-<version>-windows-amd64.exe SHA256`. On Linux and macOS: `sha256sum -c SHA256SUMS`.
- [ ] On Windows, the executable runs `fb --version` and `fb --root <unpacked zip> test` from a machine with no Python installed.
- [ ] The unpacked zip passes `fb register check` and `fb validate-repo`.
- [ ] The release notes on the page match the `CHANGELOG.md` section.

### 8. Roll out to clients
- [ ] Each client folder is backed up before upgrading.
- [ ] Each client's own files (`customers/<client>/`, filled registers, `config/` copies) are carried over, never overwritten by the release's templates.
- [ ] `fb --root <client folder> register check` passes on every filled register after the upgrade.
- [ ] Any migration step in the notes is done and recorded in the client's `08_operations/` folder.
- [ ] The client's implementation lead confirms the upgrade in writing.

### 9. After the release
- [ ] The project memory or tracker records the release version and date.
- [ ] Open issues found during the release are logged for the next version.
- [ ] Local working copies (including the copy on the release owner's PC) are updated to the tag.

## If a release is wrong

Never delete a tag or replace a file in a published release: clients may already have checksums for it. Mark the release "pre-release" on its page with a one-line warning, fix on `main`, and publish the next PATCH version. Clients go back to the previous version by unpacking its zip over a backup of their own files.

## Executables are not code-signed

Windows may show a SmartScreen warning the first time `fb.exe` runs. Check the checksum against `SHA256SUMS` first, then choose "Run anyway". Signing needs a code-signing certificate. It can be added to the Windows job once the organisation has one.
