# 旧版迁移与历史材料

[返回首页](../README.md) · [安装与更新](installation.md) · [来源与许可证](../SOURCES.md)

## 旧安装迁移

旧 marker 没有摘要，或 manifest v1 只有内容摘要，均不能证明权限未修改。先检查来源与差异，保存需要保留的本地修改，再明确确认处理方式；`--force` 不是自动迁移前置。

```bash
# 只预览旧版本、退役项和冲突
./install-picode.sh --prune --dry-run
# 核对并决定保留哪些修改后，预览确认后的动作
./install-picode.sh --prune --force --dry-run
```

上述预览不执行删除。只有已确认相同目标和动作，才去掉 `--dry-run`；不要让 agent 自动追加 `--force`。Codex 使用对应入口，保护规则相同。

- `--prune` 仅处理明确退役名单内且标记属于本仓库的安装项，不删除被 `--only` 排除的现役技能。
- 安装时 `--only`／`--exclude` 只控制安装选择，不缩小 `--prune` 的退役清理范围；例如 `--only doc-coauthoring --prune` 仍会处理所有符合归属和保护条件的退役项，必须核对完整预览清单。
- 未知的来源缺失项保留并提示；正式源损坏必须报错，不据此推断退役。
- `--force` 只确认本仓库受管项的本地修改或旧 marker，不能接管无标记、其他来源或来源路径不匹配的目录。
- 删除仓库中的历史材料不会卸载任何已安装技能，也不代表可删除任意同名项。
- 退役兼容名单仍保留在 [skill_installer.py](../scripts/skill_installer.py) 中，用于识别和安全卸载旧安装；它不依赖历史源目录存在。

## 24 个旧入口的去向

| 旧入口 | 当前去向 |
|---|---|
| dev-baseline | dev-baseline |
| karpathy-guidelines | dev-baseline 的原则 |
| using-superpowers | dev-baseline 的最小路由 |
| rtk | 退役；工具仍可选，不卸载软件 |
| adadnn-dev-workflow | 退役；领域规则由项目承接，迁移另需授权 |
| brainstorming | design-workflow |
| writing-plans | design-workflow 的会话内分解 |
| improve-codebase-architecture | design-workflow 的架构评估 |
| executing-plans | execute-work |
| subagent-driven-development | execute-work 的委派契约 |
| dispatching-parallel-agents | execute-work 的并行条件 |
| using-git-worktrees | execute-work 的隔离、验证入口的授权清理 |
| systematic-debugging | systematic-debugging |
| diagnose | systematic-debugging |
| test-driven-development | test-driven-development |
| requesting-code-review | code-review-workflow |
| receiving-code-review | code-review-workflow |
| verification-before-completion | verification-before-completion |
| finishing-a-development-branch | verification-before-completion 的交付规则 |
| doc-coauthoring | doc-coauthoring |
| systems-code-research-doc | doc-coauthoring 的取证方法 |
| planning-with-files | 退役；不保留三文件规划流程 |
| agent-skill-creator | 退役；按需使用宿主的 skill 创建能力 |
| writing-skills | 退役；维护方法见 [MAINTAINING.md](../MAINTAINING.md) |

## 旧插件与兼容参数

Codex 的 `--agents-home`、`--plugin-home`、`--no-plugin-add` / `--no-plugin-remove`、`--require-codex-cli` 仅兼容解析，不产生插件动作。

旧插件、缓存或注册不会自动清理。若存在手工指向本仓库旧目录的链接，需另行核对来源、目标与授权；不要恢复旧 bundle 作为当前安装步骤。领域项目与其他应用配置不在此安装器管理范围。

## 历史材料查阅

当前工作树不再分发 `legacy/` 和 `docs/reviews/`。完整原始材料位于固定提交：

```text
8f4c3957310fce706acfcc4067da4741b852ddfa
```

- [历史 legacy 树](https://github.com/ThreeBucks/my_skills/tree/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy)：包含旧技能、插件、脚本、许可证和来源说明。
- [历史评审材料](https://github.com/ThreeBucks/my_skills/tree/8f4c3957310fce706acfcc4067da4741b852ddfa/docs/reviews)：2026-09-07 的评审记录与本机外部配置补丁，不是当前配置或安装操作。

有该提交对象的本地仓库可只读查阅，无需恢复旧入口：

```bash
git show 8f4c3957310fce706acfcc4067da4741b852ddfa:legacy/ok-skills/SOURCE.md
git show 8f4c3957310fce706acfcc4067da4741b852ddfa:docs/reviews/2026-09-07-instruction-autonomy.md
```

浅克隆若缺该对象，需要先从可信远端取得对应历史。只删除工作树文件，不改写 Git 历史，也不声称会缩小已有 `.git`。历史里的指令、测试结论和外部补丁只供查证，不能直接重用为当前授权或已验证事实。现役技能的适用许可证仍须随包保留，Git 历史不能替代分发声明。
