# repository-dependency-license-change-alert-20260704

## 解决的痛点
Dependency updates often sneak in new licenses, but maintainers only notice after release review.

## 为什么现在值得做
Open-source governance, automated review, and supply-chain security remain hot as AI agents submit more dependency PRs.

## 安装 / 运行
需要 Python 3.9+，运行时无第三方依赖。

```bash
python repository_dependency_license_change_alert.py --help
python repository_dependency_license_change_alert.py examples/before.json examples/after.json
```

## 示例
`examples/` 目录提供可直接运行的示例输入。上述命令会输出适合 CI 和 Agent 工作流消费的 JSON 或 Markdown。

## 自检
```bash
python self_check.py
```

## 路线图
- SPDX compatibility rules
- GitHub Action comments
- npm/pip/cargo lock parsing
- allow/deny policy files

## 许可证
MIT
