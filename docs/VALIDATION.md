# Validation record

## 0.2.1 release checks

The release pins `uptime-kuma-api2` 2.10.1 and builds with setuptools 84.2.1.
The PR checks cover Python 3.11–3.13 on Linux and Windows, plus a disposable
Kuma 2.5.12 instance. The release-artifacts workflow repeats those checks on
the merged commit, installs the built wheel in a clean environment and runs
offline setup and validation. See the GitHub release notes for that run.

## 0.2.1 candidate — 28 November 2026

Local runs used Windows x64, Python 3.12.10, Node.js 22.17.0 and
`uptime-kuma-api2` 2.9.0. The disposable Kuma runs used 2.5.9
(`df601c58d9205562f34cfe5ef35264b341019d19`) and 2.5.12
(`5aa5dec425f8a955b54e150636979a6927745ec5`).

| Check | Result |
| --- | --- |
| Offline tests | 64 passed, 5 live cases skipped |
| Live Kuma tests | 4 passed, 1 real Discord case skipped per target |
| Ruff, package metadata and dependencies | Lint, format, Twine and `pip check` passed |
| Fresh wheel install | Installed in a clean environment. Version, `--init`, and text/JSON `--validate` passed |
| Release contents | Wheel, source distribution and source ZIP checked against the SHA-256 manifest. Source archives checked for unintended files |

The live checks include the explicit `.env` login and separate fresh 2FA codes for
plan/apply/plan, plus rejection of missing, invalid, expired and replayed codes.
Actual Discord delivery remains opt-in. The pinned hosted target for the next run
is 2.5.12.

## 0.2.0 release evidence

Validated on **21 November 2026** using Windows x64, Python **3.12.14**, Node.js
**22.17.0**, Uptime Kuma **2.5.9** and `uptime-kuma-api2` **2.9.0**.

The upstream checkout was pinned to commit
`df601c58d9205562f34cfe5ef35264b341019d19`. No upstream source was modified.

| Check | Result |
| --- | --- |
| Offline pytest suite | **60 passed**; opt-in integration cases skipped in the default run |
| Opt-in integration suite | **4 passed, 1 skipped**, 171.35 seconds |
| Live HTTP, TCP and ping health; groups and assignments | Passed against the disposable 2.5.9 server |
| Plan/apply/re-plan, repeat-run no-op, configured drift refusal | Passed |
| Real 2FA login, missing/invalid/expired/replayed-code rejection | Passed |
| CLI plan/apply/plan with unused 2FA codes | Passed |
| Real monitor DOWN/UP through the Discord provider to a local receiver | Passed |
| Maintenance activation, alert suppression and resumption | Passed |
| Upstream maintenance model with virtual-clock DST/duration cases | Four scenarios passed |
| Ruff lint and formatting | Passed |
| Package installation and console entry point | Passed |
| Offline example schema validation | Passed |
| Installed dependency consistency (`pip check`) | Passed |
| Source distribution and universal Python wheel build | Passed |
| Source archive content/privacy scan | Passed |
| Actual Discord API acceptance and visible test-channel messages | **Not run: dedicated webhook still required** |
| GitHub Actions matrix | Passed on main, 22 November 2026; six platform/Python jobs plus Kuma integration |

Tests run against an isolated server with a generated disposable account,
loopback endpoints, reserved example domains and a nonfunctional webhook placeholder.
The real Discord test is explicitly opt-in and was skipped. The source archive excludes local
environments, test caches, generated metadata, local configuration, logs and
non-project files. The source scan checks private addresses, personal paths,
email addresses, numeric Discord IDs and real-looking webhook tokens. Loopback
addresses in test fixtures are intentional. A scan is
an additional check, not a replacement for a maintainer's review before publishing.

See [INTEGRATION.md](INTEGRATION.md) for reproducible commands and the exact scope
of the runtime and virtual-clock checks. The important findings are that Kuma
rejects reused 2FA codes, and that missing/repeated UK local times have specific
scheduler behavior. A UK 03:00-03:30 schedule avoids the clock-change hour.

See [VERIFICATION.md](VERIFICATION.md) for the remaining release gate. The live
maintenance test activates/pauses a window; natural boundary timers and DST are
exercised in the separate upstream model process. These results do not claim
full-server time travel, real Discord delivery or compatibility with untested
Kuma versions/platforms.

The 0.2.0 release adds setup, JSON/check workflows, apply exclusion,
trust/timeout controls and validated monitor settings. The offline suite covers
those features; the live suite exercises the current CLI and new monitor fields.
[Hosted CI passed on the merged commit](https://github.com/mormied22/kumaops/actions/runs/45036279592). The real Discord test remains
skipped because no dedicated webhook was supplied.

The [tag-triggered run](https://github.com/mormied22/kumaops/actions/runs/45036995464)
passed the six offline jobs and failed a live 2FA login. The latest reviewed
[main run](https://github.com/mormied22/kumaops/actions/runs/45042691416) passed
all seven jobs. The 0.2.1 suite tightens timing and checks the reason for
invalid-code rejection.

The real-server alert fixture explicitly sets maxretries to zero and retryInterval
to 20 seconds; omitted production settings retain their previous client defaults.
