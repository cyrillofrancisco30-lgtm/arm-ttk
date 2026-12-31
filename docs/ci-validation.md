# XA-TRUST CI Validation

## Run #4 (GitHub Actions, workflow_dispatch)
- Workflow: XA-TRUST validation (xa-trust-validation.yml)
- Runner: windows-latest, Pester via arm-ttk/GitHubWorkflow/Steps/RunPester.ps1
- Result: SUCCESS, exit code 0
- Tests: 606 passed, 0 failed, 53 pending, 0 skipped, 0 inconclusive
- Test duration: 70.05s

## Scope
This run executes the ARM-TTK test suite (Azure ARM template validation
rules: URI construction, unreferenced variables, VM parameters, preview
SKUs, required messages, positive and negative cases). It evidences a
reproducible automated test execution. It is not, by itself, verification
of cryptographic claims.

## The 53 pending tests
All 53 come from a single -Pending test in
unit-tests/_arm-ttk-module/arm-ttk.module.tests.ps1, generated once per
module file: "Should have an EXAMPLE". 61 of 77 .ps1 files under arm-ttk/
contain no example section, so the upstream suite keeps this documentation
criterion pending. Pending is neither passed nor failed; it is tracked
documentation debt, not a functional failure.

## Branch protection (master)
Ruleset "protect-master" (id 30973996), no bypass actors:
- Changes only via pull request
- Required status check: pester (runs on every push/PR, no paths filter)
- Force push and branch deletion blocked
Verified both ways: PR #2 merged with pester SUCCESS (mergeStateStatus
CLEAN); direct push rejected with GH013 rule violations.
Note: homologation/validate checks do not run on PRs (push/workflow_run
triggers only), so they are intentionally not required.
