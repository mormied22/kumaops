# Maintainer release guide

## Prepare the release

1. Update `pyproject.toml`, `src/kumaops/__init__.py` and [CHANGELOG.md](../CHANGELOG.md)
   together. Run the checks in [CONTRIBUTING.md](../CONTRIBUTING.md) and
   [INTEGRATION.md](INTEGRATION.md).
2. Record exactly what passed and which versions were used in [VALIDATION.md](VALIDATION.md).
   Keep credentials, real webhooks and private logs out of release material.
3. Merge through the required checks on `main`. Run the GitHub Actions
   [release-artifacts workflow](https://github.com/mormied22/kumaops/actions/workflows/release-check.yml)
   on `main` and record its commit SHA. The workflow runs the CI matrix and the
   pinned Kuma integration suite before building and smoke-testing the wheel.

To reproduce the artifact build locally from a clean checkout, use a fresh output
directory and install the development dependencies first:

```sh
python -m build --no-isolation --outdir dist/release
python tools/package_release.py --output-dir dist/release
```

The packager verifies the source ZIP and lists three files in `SHA256SUMS.txt`.
Use `sha256sum -c SHA256SUMS.txt` on GNU/Linux or `shasum -a 256 -c SHA256SUMS.txt`
on macOS. On PowerShell, run `Get-FileHash -Algorithm SHA256` on each artifact and
compare the values with the matching lines in the file.

## Publish on GitHub

1. Download `kumaops-release` from the successful workflow run. Inspect the source
   ZIP and source distribution, then verify the hashes. Keep this artifact set
   together and use the run's exact source commit for the release tag.
2. Draft a release for `v<VERSION>` pointing to that commit. Attach the wheel,
   source distribution, source ZIP and `SHA256SUMS.txt`. State the tested Kuma
   version in the notes and distinguish the loopback notification check from
   actual Discord delivery.
3. After publishing, verify the public release link, asset names and checksums.
   Download the wheel into a fresh virtual environment and run the [quick start](../README.md#your-first-deployment)
   through offline validation.

GitHub Releases provides the public install path. PyPI distribution requires
[Trusted Publishing setup](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
and a first upload. Update the public install instructions once a PyPI release
is available.
