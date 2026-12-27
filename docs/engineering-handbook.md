# Ubuntu Upstream Engineering | Engineering handbook

[Repository](../README.md) · [Backport playbook](backport-playbook.md) · [Historical case](../cases/typer-click/README.md) · [CI](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions)

**Purpose:** demonstrate reproducible bug investigation, regression testing, patch application, package construction and independent verification of a published upstream compatibility defect. AI-assisted maintenance lab. No independently authored upstream fix, accepted PR, or Ubuntu source-package backport is claimed.

## 1. Beginner: the software maintenance lifecycle

A defect is behavior that violates a requirement. A bug report states the symptom, affected versions and reproduction. A patch is a minimal change to correct a defect. A regression test demonstrates the original behavior fails and the corrected behavior passes. Upstream is the original project; downstream distributes or integrates it. A backport adapts an upstream fix to an older supported version without importing unrelated features.

A package is a distributable unit containing files and metadata. A Debian binary package (.deb) differs from a Debian source package, which contains source, Debian packaging and patches. Building a local binary example is not evidence of backporting a real Ubuntu source package.

| Level | Learning goals |
|---|---|
| Beginner | Bug, reproducible example, test, Git patch, package and version |
| Intermediate | Run synthetic patch/package experiments and read before/after evidence |
| Advanced | Investigate real compatibility regression, trace API contract, isolate environments |
| Expert | Backport selection, Debian packaging, SRU process, review and risk |

## 2. Architecture: three separate experiments

```mermaid
flowchart TB
    O["Engineer / CI"] --> S["regression.py: synthetic parser tests"]
    O --> P["patch_lab.py: temporary Git repo"]
    P --> OLD["Known buggy flags.py + test"]
    P --> DIFF["Generate diff, restore, apply patch"]
    DIFF --> NEW["Same test passes after patch"]
    O --> DEB["scripts/deb-lab.sh"]
    DEB --> BIN["Build/extract 1.0-1 and 1.0-2 .deb"]
    BIN --> T["Compare CLI output"]
    O --> U["cases/typer-click/reproduce.sh"]
    U --> V1["Typer 0.15.3 / Click 8.2.0"]
    U --> V2["Typer 0.16.0 / Click 8.2.0"]
    V1 --> F["Expected TypeError in help"]
    V2 --> PASS["Help + argument execution succeed"]
    O --> ENV["reproducibility.py: tool versions"]
```

| File | Purpose |
|---|---|
| regression.py | Local Boolean parsing example and unit tests |
| patch_lab.py | Generate and apply minimal diff to a temporary Git repository |
| reproducibility.py | Record platform and tool version/error metadata |
| scripts/deb-lab.sh | Build and extract two synthetic binary packages; no installation |
| cases/typer-click/reproduce.sh | Separate pinned primary-dependency virtual environments |
| docs/backport-playbook.md | Procedure for a genuine source package backport (not executed) |
| docs/incident-template.md | Structured investigation report |
| docs/evidence-policy.md | Scope and verification rules |

## 3. Intermediate: bug reproduction and patch verification

The synthetic bug is bool("false") returning True because any nonempty Python string is truthy. The fix interprets normalized textual values rather than generic truthiness. The regression.py example rejects unknown Boolean strings; patch_lab.py and the binary package demo instead check membership in a true-value set, so unknown strings become false there. They are separate teaching examples, not one shared production parser. A real change would agree an explicit contract for unknown values.

```mermaid
sequenceDiagram
    participant L as Patch lab
    participant G as Temporary Git repo
    participant T as Regression test
    L->>G: Initialize and stage old source and test
    L->>T: Run same assertions against old code
    T-->>L: Nonzero exit
    L->>G: Write corrected implementation
    L->>G: git diff, restore staged version
    L->>G: git apply --check, then git apply
    L->>T: Run identical assertions
    T-->>L: Exit zero
    L->>L: Report patch + before/after + verification
```

```bash
python3 regression.py
python3 patch_lab.py
python3 reproducibility.py
python3 -m unittest discover -v
```

The lab creates a fresh temporary directory, does not require an existing Git identity or alter a user's repository, and cleans up. It verifies nonzero-before and zero-after. A broad nonzero code can be caused by a missing dependency rather than the intended bug; a stronger real test asserts the failure signature and relevant output.

### Debian package structure and synthetic build

```mermaid
flowchart LR
    C["DEBIAN/control: name, version, arch, maintainer"] --> B["dpkg-deb --build"]
    A["usr/bin/flag-parser-lab: executable"] --> B
    B --> P["Local .deb"]
    P --> X["dpkg-deb -x into temporary directory"]
    X --> O["Run extracted CLI"]
    O --> T["Assert false / yes behavior"]
```

The script builds flag-parser-lab versions 1.0-1 and 1.0-2. The control file sets Architecture: all because the demo is a Python script. Debian versions have upstream version and Debian revision; the revision increases for the correction. The example extracts the packages rather than installing them on the host, uses a temporary directory and verifies old false -> True, corrected false -> False, corrected yes -> True. It does not run package maintainer scripts, dependency installation or a full source build.

```bash
bash scripts/deb-lab.sh
```

Requires Bash, Python 3 and dpkg-deb on a Debian/Ubuntu system. [Synthetic package CI passed](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions/runs/52087625845).

## 4. Advanced: published Typer/Click compatibility case

Typer generates command-line interfaces using Click. An interface contract specifies how a function is called and what it returns. A dependency may change that contract, causing runtime errors in consumers that assume older behavior.

The public historical case relates to Click 8.2 and Typer's metavar compatibility. The repository links the [upstream discussion](https://github.com/fastapi/typer/discussions/1215), [compatibility PR](https://github.com/fastapi/typer/pull/1222) and [0.16.0 release](https://github.com/fastapi/typer/releases/tag/0.16.0). The original corrective work belongs to upstream maintainers.

```mermaid
sequenceDiagram
    participant U as CLI user
    participant T as Typer argument/help formatting
    participant C as Click 8.2 metavar interface
    U->>T: demo.py --help
    T->>C: Format command argument
    Note over T,C: Old Typer expects older call interface
    C-->>T: Incompatible signature / TypeError
    T-->>U: Help fails
    Note over T,C: New Typer compatibility implementation
    U->>T: Same --help in corrected environment
    T->>C: Compatible call path
    T-->>U: Help renders
```

This is a conceptual interface diagram, not an exact source stack trace. Review the actual linked diff and run log to identify the precise changed signature and call site.

### Controlled experiment matrix

| Variable | Before | After |
|---|---|---|
| Python | CI Python 3.12 | Same |
| Typer | 0.15.3 | 0.16.0 |
| Click | 8.2.0 | 8.2.0 |
| Rich | 14.0.0 | 14.0.0 |
| Command | demo.py --help | Same |
| Expected | TypeError mentioning make_metavar | Help exits 0; Ada argument prints Ada |

```bash
bash cases/typer-click/reproduce.sh
```

Requires Python venv/pip and network access to PyPI. Separate venvs prevent installed versions from contaminating each other. The script checks the error signature and normal invocation. It records pip freeze; primary dependencies are pinned, but not every transitive dependency is hash-locked, so future execution can still vary. [Historical reproduction CI](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions/runs/52087625762) passed. This is independently reproduced historical behavior, not an original upstream patch.

## 5. Expert: actual upstream and Ubuntu maintenance workflow

```mermaid
flowchart TD
    R["Public report + affected versions"] --> A["Reproduce on affected version"]
    A --> B{"Reproducible?"}
    B -->|No| C["Collect missing environment evidence"]
    C --> A
    B -->|Yes| D["Trace source; isolate regression"]
    D --> E["Minimal fix + failing test"]
    E --> F["Test corrected behavior and related cases"]
    F --> G["Submit under upstream contribution rules"]
    G --> H["Maintainer review; revise"]
    H --> I["Accepted upstream fix, if approved"]
    I --> J["Evaluate older Ubuntu source package"]
    J --> K["Adapt patch; build; test and document rollback"]
    K --> L["Downstream review and release process"]
```

A real upstream submission must follow the project's contribution, licensing and AI disclosure rules. Do not submit synthetic exercises as bugs. An accepted fix requires actual maintainer review; no such acceptance is represented here.

For a real Ubuntu package backport, work in a disposable VM matching the affected release. Record source package version, architecture, public issue and upstream commit. Enable source repositories, use apt source and apt build-dep, reproduce first, inspect Debian patch convention (often quilt with 3.0 (quilt) source format), adapt the minimum necessary change, update debian/changelog, build via dpkg-buildpackage or appropriate clean builder, run package-specific tests and autopkgtest where available, then verify installation/rollback in the disposable VM. Use Ubuntu's actual stable-release-update process for official updates; a locally built package is not an official SRU.

```mermaid
flowchart LR
    S["Upstream source + Ubuntu packaging"] --> P["Minimal backported patch"]
    P --> B["Clean source-package build"]
    B --> A["Binary .deb artifacts"]
    A --> T["Affected-release regression and autopkgtest"]
    T --> E["Evidence + version + review"]
```

This diagram is a proposed real backport process, not an implemented CI path. ABI/API differences, patch conflicts, dependency versions and release policy must be examined rather than blindly cherry-picking.

### Troubleshooting and evidence checklist

| Issue | Investigation |
|---|---|
| Old test unexpectedly passes | Check exact installed versions, command, fixture and environment |
| Failure differs from expected signature | Inspect stderr; separate setup errors from defect |
| Patch does not apply | Examine context and affected branch, avoid forced unrelated changes |
| New version fixes example but breaks others | Expand regression coverage, review compatibility |
| Package builds but install fails | Dependencies, maintainer scripts, permissions, architecture |
| CI passes but upstream rejects | Respect scope, policy, review feedback and coding conventions |

Save actual before/after commands, exit status and relevant logs, version inventory, patch, tests, package metadata/checksums, cleanup and known limitations. Avoid proprietary data. Review generated code before attributing it to personal work.

## 6. Interview defense

- What makes a reproducible defect useful? Minimal case, exact affected environment, expected and observed behavior, reliable assertion.
- Why keep the same regression test before and after? Controls the success criterion rather than changing the test to fit the fix.
- Why not backport an entire new release? Larger behavioral changes increase regression risk in stable distributions.
- Why distinguish source and binary packages? Source-package provenance and patch/build process are required for reproducible maintenance; a .deb alone cannot establish that.
- How can git bisect help? With a reliable good/bad test, narrow a regression range by binary search across commits; ensure environment and test determinism.
- What remains? A real source-level upstream investigation with original fix submitted/reviewed, a genuine Ubuntu source-package backport, clean build and affected-release verification. The existing historical reproduction and synthetic package examples are evidence for smaller claims.

### Interview demo

Show patch_lab.py's before/after result, read the diff, compare extracted Debian package behavior, then explain the actual Typer/Click contract failure with upstream attribution. Walk through how you would evaluate a backport without claiming to have already submitted it.

### References

- [Debian New Maintainers' Guide](https://www.debian.org/doc/manuals/maint-guide/)
- [Ubuntu packaging guide](https://canonical-ubuntu-packaging-guide.readthedocs-hosted.com/)
- [Ubuntu stable release updates](https://documentation.ubuntu.com/sru/)
- [git apply](https://git-scm.com/docs/git-apply)
