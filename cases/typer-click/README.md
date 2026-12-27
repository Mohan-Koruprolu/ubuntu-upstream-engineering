# Historical upstream compatibility investigation

The public [Typer discussion #1215](https://github.com/fastapi/typer/discussions/1215) describes a CLI help failure after Click 8.2 changed the metavar call interface. Typer 0.15.3 still used the earlier interface; Typer 0.15.4 temporarily restricted Click, and [Typer 0.16.0](https://github.com/fastapi/typer/releases/tag/0.16.0) incorporated compatibility changes. See [upstream PR #1222](https://github.com/fastapi/typer/pull/1222). The related [Debian bug #1098619](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1098619) illustrates downstream build impact.

Run `bash cases/typer-click/reproduce.sh` on a disposable Python 3.12 environment. It isolates exact versions in separate temporary virtual environments, checks the old failure signature and asserts the corrected help and normal execution. The script requires PyPI access.

This is an independent AI-assisted reproduction of a historical bug; the original fix belongs to upstream maintainers. It is not a submitted contribution or Ubuntu package backport. See CI for observed results.
