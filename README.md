# my_skills

面向 PiCode 与 Codex 的通用工程工作流集合。正式分发仅有 **8 个入口**，PiCode 默认只加载 **dev-baseline**；项目知识、领域排障和平台工具由目标项目或宿主提供。

## 八个入口

| Skill | 职责 |
|---|---|
| [dev-baseline](skills/dev-baseline/SKILL.md) | 上下文、授权、最小路由与证据纪律；唯一默认 |
| [design-workflow](skills/design-workflow/SKILL.md) | 需求澄清、决策依赖、方案比较、范围与验收 |
| [execute-work](skills/execute-work/SKILL.md) | 按批准范围实施，管理依赖，按需委派与并行 |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | 通用诊断与可证伪假设 |
| [test-driven-development](skills/test-driven-development/SKILL.md) | 行为变更的 RED → GREEN → REFACTOR |
| [code-review-workflow](skills/code-review-workflow/SKILL.md) | 发起、执行和接收评审，覆盖未提交变更 |
| [doc-coauthoring](skills/doc-coauthoring/SKILL.md) | 取证、技术表达、配图与读者检查 |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | 当前状态验收、准确声明结果与已授权交付 |

每个任务选择一个主流程，按需补充方法，不串联全部技能。规划默认留在会话或宿主任务列表；正式文档按明确要求交付。复用已有批准，不自动创建工作区、安装依赖、提交或发布。

## 快速开始

需要 Python 3.9+ 和 Bash。从仓库根目录先预览，再按确认的目标执行：

```bash
./install-picode.sh --dry-run
./install-picode.sh
```

Codex 使用相同技能，入口为 `./install-codex.sh`，也支持 `--dry-run`。不会注册插件或修改 marketplace。

精选安装和卸载预览：

```bash
./install-picode.sh --only dev-baseline,design-workflow --dry-run
./uninstall-picode.sh --dry-run
```

预览不授权真实写入或删除。安装冲突时先读原因，不自动追加 `--force`。安装后在新会话核对实际技能解析路径；安装成功不证明加载了本仓库版本。

## 仓库导航

| 位置 | 内容 |
|---|---|
| [安装与更新](docs/installation.md) | 参数、默认加载、冲突保护、卸载与失败恢复 |
| [旧版迁移与历史](docs/migration.md) | 退役入口、旧安装迁移、归档材料的固定历史位置 |
| [维护与验证](MAINTAINING.md) | 修改方法、测试入口与行为评估边界 |
| [来源与许可证](SOURCES.md) | 上游版本、随包声明、本地取舍及待核实项 |
| [skills/](skills/) | 唯一分发来源；每项包含正文、必要参考与许可证 |
| [scripts/](scripts/) | 安装器实现；根目录四个 shell 脚本是兼容入口 |
| [tests/](tests/) | 结构、安装器测试和行为场景 |

## 验证

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
git diff --check
```

安装器测试仅使用临时目录，不修改真实 home。行为场景以 [tests/workflow_cases.py](tests/workflow_cases.py) 为准；结构测试不会运行模型，不能替代行为评估。
