# Ubuntu Upstream Engineering Lab

AI-assisted local regression and patch-validation practice. No upstream acceptance, external contribution or real Ubuntu package backport is claimed.

```sh
python3 regression.py
python3 patch_lab.py
python3 reproducibility.py
python3 -m unittest discover -v
```

The synthetic patch lab initializes a temporary Git repository, demonstrates a failing test, applies a locally generated patch and verifies that the same test passes. The environment collector records toolchain metadata.

Read [the backport playbook](docs/backport-playbook.md) and [investigation template](docs/incident-template.md) before working on a real public issue. A genuine upstream investigation needs a public issue, affected version, reproducer, reviewed patch and before/after evidence. A genuine Ubuntu backport additionally needs an actual package build and testing.

[CI](https://github.com/Mohan-Koruprolu/ubuntu-upstream-engineering/actions) covers the local exercises only.
