# 安装、更新与卸载

[返回首页](../README.md) · [旧版迁移](migration.md)

## 入口与目标

需要 Python 3.9+ 和 Bash。安装器只读取本仓库 `skills/*/SKILL.md`，不下载上游、不展开旧插件或 bundles。源目录缺入口、名称不匹配或包含不安全路径时先报错，不将来源损坏当成退役。

| 平台 | 安装／卸载入口 | 默认 home | 默认技能目录 |
|---|---|---|---|
| PiCode | `./install-picode.sh` / `./uninstall-picode.sh` | `${PICODE_HOME:-~/.picode}` | home 下 `skills`，可由 `PICODE_SKILLS_DIR` 覆盖 |
| Codex | `./install-codex.sh` / `./uninstall-codex.sh` | `${CODEX_HOME:-~/.codex}` | home 下 `skills` |

所有命令从仓库根目录执行。根 shell 入口和 `scripts/` 下对应 Python 入口均保留；核心实现为 [skill_installer.py](../scripts/skill_installer.py)。

## 安全预览与选择

```bash
./install-picode.sh --dry-run
./install-picode.sh --only dev-baseline,design-workflow --dry-run
./install-picode.sh --exclude systematic-debugging --dry-run
./uninstall-picode.sh --only doc-coauthoring --dry-run
```

确认动作后再去掉 `--dry-run`。Codex 替换命令中的平台名即可。

| 参数 | 含义 |
|---|---|
| `--only` / `--exclude` | 逗号分隔的技能名，可重复；未知名称报错 |
| `--picode-home` / `--codex-home` | 指定相应平台的 home，可用于隔离测试 |
| `--skills-dir` | 相对该 home 的目录，或专用绝对目录 |
| `--dry-run` | 只预检和输出操作，不写安装目录或默认配置 |
| `--no-defaults` | 不更新 PiCode 默认配置；Codex 本来就不写默认项 |
| `--force` | 经核对后确认覆盖／删除属于本仓库的本地修改或旧 marker，不能接管第三方目录 |
| `--prune` | 仅安装时可用；处理明确退役的受管项，详见[迁移说明](migration.md) |

精选安装不会自动补齐其他技能。只安装文档技能时不会自动安装底座，也不会写入指向不存在底座的默认项；未安装能力需由宿主已有技能提供，不能假装可用。

目标拒绝路径穿越、任意用户符号链接、根目录、安装器进程的用户 home 本身及与源码重叠的目录；技能目录不能等于或包含平台 home，也不能与 PiCode 默认配置路径冲突。

## 受管更新与冲突

每个安装目录包含 `.my-skills-install.json`。manifest v2 记录文件内容摘要、文件集合以及技能根目录／子目录／文件的常规权限位，不记录 ACL 或所有者。

- 普通更新仅替换来源一致、且内容、文件集合和权限均未被本地修改的受管目录。
- 来源与安装状态一致时输出 `unchanged`，不重写目录。
- 无标记或其他来源的同名目录不可接管，`--force` 也不例外。
- 预览与执行使用相同的内存操作清单，列出状态、动作、原因和汇总。多项预检冲突一次报告，任何预检冲突都不会先修改一部分安装项或默认配置。
- 无关第三方链接或坏 marker 只提示并保留；选中的同名目标仍严格拒绝处理。
- 仓库路径是来源身份的一部分。移动仓库后出现来源不匹配时，先恢复原路径或另行核对迁移；不要手改 marker 或用强制选项认领。

## 默认加载与宿主边界

PiCode 仅更新平台 home 的 `picode.md` 中由本仓库维护的标记块，默认只有实际安装的 `dev-baseline`。用户手写内容和换行保持不变，旧默认引用提示人工检查。`--no-defaults` 完全跳过默认配置更新。

Codex 安装同一集合，但不调用 Codex CLI、不修改 `~/plugins` 或 marketplace，也不配置默认加载规则。历史兼容参数见[迁移说明](migration.md)。

安装后启动新会话，核对实际解析路径。安装器不删除 Hub 同名技能、外部插件或用户手写默认项，不能保证宿主只显示本仓库的八个技能。

## 卸载

先运行相应 `uninstall-*.sh --dry-run`。确认后只卸载归属于本仓库的选定项；内容修改、权限修改、旧 marker 和符号链接仍受保护。

卸载根据安装标记枚举，不依赖旧源码目录仍存在。已知现役／退役名称已经不存在时输出 `already absent` 并成功返回；未知名称报错，同名第三方目标拒绝处理。PiCode 默认块根据剩余受管底座调整，手写内容保留。

## 中途失败与恢复

单项更新在切换前保留旧目录；切换失败时尝试恢复旧版本，恢复失败会保留备份并报告位置。不要把失败备份当成垃圾清理。

这不是完整批次事务：前面已完成的项目不会因后续失败自动回滚；不保证断电、磁盘损坏或外部并发修改下的恢复。默认配置最后更新。遇错先核对报告、安装状态与备份，再决定重试，不以预检通过推断整个更新成功。
