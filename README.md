# repository-dependency-license-change-alert-20260704

## Pain point
Dependency updates often sneak in new licenses, but maintainers only notice after release review.

## Why now
Open-source governance, automated review, and supply-chain security remain hot as AI agents submit more dependency PRs.

## Install / run
Requires Python 3.9+ and no runtime dependencies.

```bash
python repository_dependency_license_change_alert.py --help
python repository_dependency_license_change_alert.py examples/before.json examples/after.json
```

## Example
See `examples/` for runnable sample input. The command above prints machine-readable JSON or Markdown suitable for CI and agent workflows.

## Self-check
```bash
python self_check.py
```

## Roadmap
- SPDX compatibility rules
- GitHub Action comments
- npm/pip/cargo lock parsing
- allow/deny policy files

## License
MIT
