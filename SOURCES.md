# 来源与许可证

正式技能以个人仓库提交 `53f4683bbb2ed5297fe6728c54898124a7ebb509` 的定制版本为输入重新整理。当前只分发 `skills/`；不自动下载上游或重新安装旧 bundle。入口迁移关系与历史查阅方式见 [docs/migration.md](docs/migration.md)。

下表的历史链接固定到本仓库提交 `8f4c3957310fce706acfcc4067da4741b852ddfa`，不是已删除目录的当前路径。

## 来源与本地处理

| 材料 | 来源与版本 | 当前处理与证据 |
|---|---|---|
| Superpowers | https://github.com/obra/superpowers ；基于个人仓库 `53f4683` 的内置副本，未记录独立上游 SHA | 保留设计、实施、诊断、TDD、评审和验证方法，去除强制计划文件及平台流程；[历史 MIT 声明](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/superpowers/LICENSE)，相关现役技能随包保留 `LICENSE.superpowers.txt` |
| OK Skills | https://github.com/mxyhi/ok-skills ，引入提交 `f920ce42847260a7de093be2d91f40692566d5d6`，2026-06-04 导入 | 吸收诊断与架构评估方法，不分发 Pi extension、持久化计划 hooks 或 HTML/CDN 流程；[原 SOURCE.md](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/ok-skills/SOURCE.md)，许可分层见下文 |
| Karpathy Guidelines | 个人副本指向 https://x.com/karpathy/status/2015883857489522876 ，未记录独立上游 SHA | 显式假设、最小修改、可验证目标合并到底座；[历史原文](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/karpathy-guidelines/SKILL.retired.md) 仅在 frontmatter 声明 MIT，许可材料不完整 |
| Doc Coauthoring | https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring 的个人定制副本，未记录独立上游 SHA | 保留直接成稿、迭代协作与读者检查思路，正式中文入口重新整理；[历史副本](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/doc-coauthoring/SKILL.retired.md) 无随附许可证，不能推定其他子项目许可适用 |
| Matt Pocock Skills / grilling | [固定版本源码](https://github.com/mattpocock/skills/blob/7739eaed7f8f3915437a8def198a6d0d7206dbc7/skills/productivity/grilling/SKILL.md)，提交 `7739eaed7f8f3915437a8def198a6d0d7206dbc7` | 引入时已核对该提交 MIT LICENSE；依赖式追问、推荐答案及事实／决策分离融入 design-workflow，随包保留 `LICENSE.mattpocock.txt`，不分发独立 grilling 入口 |
| 个人底座与源码调研 | 本仓库 dev-baseline、systems-code-research-doc | 保留证据与协作方法，移除具名领域路由；旧稿仍可从固定历史树查阅 |
| Agent Skill Creator | https://github.com/FrancyJGLisboa/agent-skill-creator ，提交 `299b62ecacf129a645d52cbfe86279fd6fa18dc8`，2026-06-04 导入 | 已完整退役，不分发其安装脚本或模板；[原 SOURCE.md](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/agent-skill-creator/SOURCE.md) 与 [MIT 声明](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/agent-skill-creator/LICENSE) 留在历史中 |

## 导入记录与取舍

OK Skills 当时只导入 `diagnose`、`planning-with-files`、`improve-codebase-architecture`，以及 `grill-with-docs` 的 ADR／CONTEXT 格式参考；增加了本地 Codex plugin manifest、README 和来源说明，没有嵌套上游 `.git`。这些旧插件及参考不再分发。

Agent Skill Creator 当时整目录导入但排除了 `.git`，将顶层 `compatibility` 改为 `metadata.compatibility`，并添加来源记录。退役不代表宿主中任意同名安装都可以删除。

设计澄清保留八个入口，不引入 Skill 工具依赖、强制子代理、穷尽盘问或 yes 默认接受。主要选项代价、反证检查、部分回答保留、阻塞／非阻塞未知和用户停止要求是本地强化，不宣称上游提供了这些保证。

## 随包声明与许可边界

- 采用 Superpowers 方法的七个技能保留 `LICENSE.superpowers.txt`（MIT，Jesse Vincent）；不是依赖历史目录补齐许可。
- 设计和诊断技能各保留 `LICENSE.ok-skills.txt`，对应原子技能中的 Matt Pocock MIT 声明。设计技能另保留直接引入 grilling 时的 `LICENSE.mattpocock.txt`。文本相同不表示来源链相同，不因内容重复而删除随包声明。
- OK Skills 外层[原 LICENSE](https://github.com/ThreeBucks/my_skills/blob/8f4c3957310fce706acfcc4067da4741b852ddfa/legacy/ok-skills/LICENSE) 是 Apache-2.0；`diagnose`、`improve-codebase-architecture` 和所导入的 grilling 参考另有 MIT。插件元数据中的 MIT 不能证明整个 bundle 都适用 MIT。现役内容是否全部仅来自这些 MIT 子技能，仍需按所采用材料逐项核对。
- 历史 `planning-with-files/package.json` 指向 OthmanAdi/planning-with-files 并声明 MIT，但导入副本没有独立许可文件；该内容已退役，不以 Matt Pocock 的 MIT 代替其声明。
- Karpathy 副本只有 MIT 标签；文档技能缺独立许可材料；个人改写也不能自动套用相邻目录许可。这些是既存待核实项，不因删除历史目录而自动解决。

本仓库不将所有内容一概声明为同一许可证。公开分发或重新使用历史材料前，应核对具体内容的适用许可及版权声明。固定历史链接保存来源证据，但不能替代当前分发副本应携带的声明。

## 更新纪律

不整包覆盖正式技能；先核实上游变化解决的问题，再移植必要方法。一个规则只保留一个权威入口，不复制第二套门禁。维护及验证方法见 [MAINTAINING.md](MAINTAINING.md)；历史材料不是当前指令、授权或验证结论。
