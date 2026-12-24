# Code and tests: CODE-01, CODE-02, TEST-01 to TEST-05

## Code

- **CODE-01:** name values that someone may want to change (URLs, limits, timeouts, contract
  addresses, model names, feature flags) and keep them in a configuration file or module. Do not
  move every `0`, `1` or array index there: a literal whose meaning is obvious where it stands is
  fine. Secrets are not configuration to commit; read them from the environment or from the user.
- **CODE-02:** fix the cause of a warning. Suppress one only with a comment giving the reason. Check a
  clean install, the build, the linter and the running app (browser console, logs).

## Tests

- **TEST-01, TEST-02:** choose the stack's usual tool (Vitest, pytest, `flutter test`, Foundry,
  `cargo test`, `go test`) and make one documented command run everything. Write the first test with
  the first feature.
- **TEST-03 (mature only):** a workflow on `pull_request` that installs from the lock file, lints,
  builds and tests. Pin actions to commit hashes, set `permissions: contents: read`, and never use
  `pull_request_target` to run a PR's code.
- **TEST-04:** measure lines *and* branches, and enforce 90% in the tool's configuration so that it
  cannot slip. Exclude only generated code, and say so. Do not exclude hard-to-test code to reach
  the number.
- **Property tests** suit anything with a rule that holds for all inputs: encode then decode gives
  the original, totals are conserved, output is sorted, invalid input is rejected without a crash.
  Tools: fast-check, Hypothesis, glados, Foundry fuzz and invariant tests, proptest, rapid.

## TEST-05: tests that mean something

A test is useful if it fails when the code is wrong. Check by breaking the code on purpose (change a
comparison, drop a line, return a constant) and running the tests. Typical fakes:

- the expected value is computed with the function under test, or copied from its output;
- everything is mocked, so the test only checks the mocks;
- it asserts only that something is defined, or that a component renders;
- it has no assertion, or catches the failure it should report;
- a snapshot nobody has read.

Derive expected values from the specification, and test errors, limits and empty input. If the code
and a test disagree, find out which is wrong; never weaken the test just to make it pass.
