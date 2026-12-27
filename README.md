# Ubuntu Upstream Engineering Lab

**[Engineering handbook: beginner to expert, architecture diagrams, runbooks and interview guide](docs/engineering-handbook.md)**

AI-assisted software maintenance practice: reproduce defects, validate patches, capture build environments and investigate published upstream regressions.

```sh
python3 patch_lab.py
python3 -m unittest discover -v
bash scripts/deb-lab.sh
```

The synthetic patch lab verifies a failing test becomes passing after a Git patch. The Debian lab builds and extracts two local binary packages and checks old vs corrected behavior without system installation.

## Published upstream case study

[Typer / Click 8.2 compatibility regression](cases/typer-click/README.md): isolates affected and corrected versions in separate virtual environments and asserts the old CLI help error and fixed behavior. The historical bug and original fix belong to the upstream maintainers. [Reproduction CI](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions/runs/52087625762) passed, as did the [synthetic Debian package build and test](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions/runs/52087625845).

No external PR, maintainer acceptance or genuine Ubuntu source-package backport is claimed. See the [backport playbook](docs/backport-playbook.md) for that separate workflow.

[All CI runs](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions)
