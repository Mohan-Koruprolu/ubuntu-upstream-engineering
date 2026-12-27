# Ubuntu package backport investigation

Status: procedure only; no upstream contribution or package build claimed.

1. Choose a publicly reported non-security bug and record the upstream issue, affected Ubuntu release, package version, and fixing commit.
2. In a disposable Ubuntu VM, enable source repositories, obtain the affected source with apt source, and install build dependencies with apt build-dep.
3. Reproduce the defect and save a failing regression test. Record the exact environment and commands.
4. Inspect the upstream patch and licensing. Adapt only the necessary changes using the package's patch conventions (often quilt).
5. Update debian/changelog with a local version, build with dpkg-buildpackage, and inspect the generated package.
6. Install only in the disposable VM. Repeat the regression and relevant autopkgtest tests; record actual output and rollback instructions.
7. If appropriate, submit the minimal patch to the relevant upstream or Ubuntu tracker and disclose AI assistance according to project rules.

## Evidence checklist

- Public issue and upstream fix URLs
- Before/after package versions and test logs
- Patch diff and explanation of compatibility changes
- Build log, package checksums, regression results
- Review status (submitted, accepted, or not submitted)

Do not label a local adaptation an upstream contribution unless it was actually submitted. Do not publish credentials, private logs or vendor source.
