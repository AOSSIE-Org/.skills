# Libraries and packages: PKG-01, PKG-02

Both are for mature projects. Incubating ones prepare for them: a clean public API, correct package
metadata, and a build that works from the project's folder.

- **Package:** `name` (scope or name agreed with the admins), `license`, `repository`, `files` (publish
  only what users need), `exports` and `types`. Inspect the result with `npm pack --dry-run`, and
  install the tarball in an empty project to test it.
- **npm (PKG-01):** ask the admins on Discord for access to AOSSIE's npm organization. Publish from
  CI on version tags with npm's *trusted publishing* (OIDC), which needs no stored token and adds
  provenance. Run the tests first. Pin actions to commit hashes and give the job only
  `id-token: write` and `contents: read`; attach release files in a separate job.
- **Releases (PKG-02):** attach the `npm pack` tarball to the GitHub release, and document how to
  install from it: `npm install https://github.com/AOSSIE-Org/<repo>/releases/download/v1.2.3/<file>.tgz`.
  For browser libraries, attach the bundled file too.
- **Versions:** SemVer, with notes that point out breaking changes.
- **Dependencies:** as few as possible, and no install scripts.

Other languages: use their registry (PyPI, crates.io, pub.dev, Maven Central) in the same way.
