# Changelog

本文件记录AI智能体5级用法工作流的所有重要变更。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
并且本项目遵循 [语义化版本控制](https://semver.org/lang/zh-CN/)。

---

## [4.0.0] - 2026-12-25

### 🎉 重大变更：输入深度理解版（Input Deep Comprehension）

v3.0 解决了「让 AI 理解项目」，v4.0 补上更前置的一环：**让 AI 深度解码使用者的输入**。代码审查审不出「需求理解得对不对」，方向错了全盘返工。本版把「听懂人话」从经验变成可执行协议，并同步修复全仓文档版本不一致问题。

#### 新增
- ✨ **输入深度理解协议（ICP）**：三层意图解码（表层/情境/深层价值）→ 7 槽位结构化 → 编号隐含假设清单 → 歧义五分类 + 证据分级 L0-L3 → 自适应澄清档位 D0-D3 → 提问预算与停止条件 → 常见误读防线
- ✨ **黄金法则升级为 4 条**：新增「法则一：输入先解码」
- ✨ **AGENTS.md 对接与指令层级**：明确 chat 指令 > 就近 AGENTS.md > 根认知文件 > 通用惯例的冲突裁决顺序
- ✨ **七步工作流增强**：步骤 2 升级为「输入解码与需求澄清」，步骤 6 引入 L2 证据门槛
- 🛠️ **新工具 intent_analyzer.py**：启发式 7 槽位抽取、模糊词/歧义检测、清晰度评分、D0-D3 档位建议、生成解码工作单骨架（支持 `--json`）
- 📄 **新参考文档**：`references/input-comprehension.md`（完整方法论 + REQCLARIFYBENCH / Context Engineering / SDD / grill-me 等业界映射 + 端到端示例）
- 📄 **新模板**：`scripts/templates/clarify-intent.md`（可直接填写的输入解码工作单，含交接契约）

#### 优化
- ♻️ **Clarify Protocol 升级**：假设清单显式编号、澄清问题带 2-4 候选与推荐默认、支持「全部按默认」一键通过、按 D0-D3 档位自适应
- ♻️ **SKILL.md frontmatter 重写**：符合 Agent Skills 规范，明确触发条件与排除项
- ♻️ **工具适配速查现代化**：补充 Claude Code、Gemini CLI、Trae、Qoder、OpenCode 等 2026 生态工具

#### 修复（文档一致性）
- 🐛 **版本脱节**：根目录 `README.md`、`assets/quick-reference.md`、`references/detailed-guide.md` 停留在 v2.0，全部同步至 v4.0
- 🐛 **失效引用**：移除 README 中并不存在的 `docs/api.md`、`docs/deploy.md`
- 🐛 **过时规划**：`CHANGELOG.md` 的「版本规划」仍停在 2.1.0/2.2.0，更新为 v4.x 规划

#### 参考的业界实践
Anthropic《Effective Context Engineering for AI Agents》(2025.9)、GitHub Spec Kit / Kiro Spec-Driven Development、REQCLARIFYBENCH (ACM 2026)、`grill-me` clarifying/grilling 拆分与证据分级、AGENTS.md 开放标准（Linux Foundation AAIF）。

---

## [3.0.0] - 2026-09-18

### 🎉 重大变更：企业级增强版

针对大项目/企业级场景的全面升级，解决"AI不理解项目目的"、"需求模糊就动手"、"交付质量不稳"三大痛点。

#### 新增
- ✨ **三条黄金法则**：项目理解优先 / 上下文即燃料 / 先澄清再执行、输出必自审
- ✨ **第0步：项目认知注入**：四大认知文件体系（PROJECT_BRIEF / ARCHITECTURE / CONVENTIONS / GLOSSARY），让AI真正理解项目"为什么存在"
- ✨ **需求澄清协议（Clarify Protocol）**：复述理解 → 列出假设 → 澄清问题 → 方案先行，四步拦截方向性错误
- ✨ **七步核心工作流**：新增"自我审查（Self-Review）"和"知识沉淀"两个环节
- ✨ **企业级项目模式**：L0-L2分层上下文、架构决策记录（ADR）、质量门禁、遗留系统改造守则
- ✨ **提示词核心原则**：角色设定、思维链规划、精确约束、输出格式约定（融合"惊艳提示词"方法论）
- ✨ **常见反模式清单**：7个高频反模式及正确做法
- 🛠️ **新工具 context_builder.py**：扫描项目自动生成上下文包（含认知文件骨架和快速注入块）

#### 新增文件
- `references/project-brief-template.md` - 项目认知文件模板（四件套）
- `references/adr-template.md` - 架构决策记录模板
- `references/tool-adaptation.md` - 工具适配详细指南（自SKILL.md迁移，含决策树）
- `scripts/tools/context_builder.py` - 项目上下文构建器

#### 优化
- ♻️ **SKILL.md 重构**：工具列表精简为速查表（详细内容迁移至 tool-adaptation.md），新增快速导航，聚焦方法论
- ♻️ **README 工具清单**：新增 context_builder.py 说明

---

## [2.1.0] - 2026-09-01

### 🎉 重大变更

#### 新增
- ✨ **全面工具支持**：扩展支持所有AI智能体工具
- ✨ **云端AI智能体**：新增Devin AI、OpenHands、SWE-agent、AutoCodeRover支持
- ✨ **IDE集成AI**：新增JetBrains AI Assistant、Amazon Q Developer、Sourcegraph Cody支持
- ✨ **代码补全工具**：新增Tabnine、Codeium、Supermaven、Tabby、Continue.dev支持
- ✨ **通用AI助手**：新增Google Gemini、Microsoft Copilot支持
- ✨ **开源AI工具**：新增Aider、LLaMA Code、StarCoder、CodeLlama、DeepSeek Coder支持
- ✨ **工具对比矩阵**：扩展为完整的20+工具对比表
- ✨ **工具使用技巧**：为每种工具提供具体的使用示例

#### 优化
- ♻️ **主技能文件**：扩展工具适配指南，覆盖20+种AI工具
- ♻️ **快速参考卡**：更新工具对比表格，添加更多工具特性
- ♻️ **README文档**：更新工具列表和使用说明

#### 修复
- 🐛 **工具覆盖不全**：解决只支持6种工具的问题
- 🐛 **文档不一致**：统一所有文档的工具列表

### 📦 新增内容
- 新增10+种AI工具的使用指南
- 扩展工具特性对比表
- 更新工具选择矩阵

### 🔧 技术细节
- 支持的AI工具：20+种
- 支持的编程语言：所有主流语言
- 支持的项目规模：从小功能到大型系统
- 覆盖场景：云端IDE集成、本地IDE集成、命令行工具、开源工具

---

## [2.0.0] - 2026-09-01

### 🎉 重大变更

#### 新增
- ✨ **通用化设计**：从仅支持Codex扩展为支持所有AI智能体工具
- ✨ **工具适配指南**：新增6种主流AI工具的使用技巧
  - OpenAI Codex
  - GitHub Copilot
  - Claude (Anthropic)
  - GPT-4/ChatGPT
  - Cursor
  - Windsurf
- ✨ **快速参考卡**：新增便于快速查阅的参考文档
- ✨ **工具对比矩阵**：新增工具特性对比表

#### 优化
- ♻️ **主技能文件**：重构为通用版本，适用于任何AI工具
- ♻️ **详细指南**：扩展为包含所有工具的使用指南
- ♻️ **模板文件**：优化为通用模板，适用于任何编程语言

#### 修复
- 🐛 **文档一致性**：统一所有文档的术语和格式
- 🐛 **示例准确性**：修正示例代码中的错误

### 📦 新增文件
- `assets/quick-reference.md` - 快速参考卡
- `AI智能体5级用法_优化总结.md` - 优化总结文档
- `AI智能体5级用法_审计报告.md` - 企业级审计报告

### 🔧 技术细节
- 支持的AI工具：6+种
- 支持的编程语言：所有主流语言
- 支持的项目规模：从小功能到大型系统

---

## [1.0.0] - 2026-09-01

### 🎉 初始发布

#### 新增
- ✨ **5级使用框架**：从基础代码生成到自主项目管理
- ✨ **核心工作流程**：5步标准化流程
- ✨ **场景模板**：4个常用场景模板
  - 新功能开发模板
  - Bug修复模板
  - 代码重构模板
  - 架构设计模板
- ✨ **检查清单**：3个质量保证检查清单
  - 代码审查清单
  - 测试验证清单
  - 安全检查清单

#### 文档
- 📚 **主技能文件**：完整的SKILL.md
- 📚 **详细指南**：深入的使用指南
- 📚 **使用说明**：README.md使用指南

### 📦 文件结构
```
ai-agent-workflow/
├── SKILL.md
├── README.md
├── assets/
│   └── quick-reference.md
├── references/
│   └── detailed-guide.md
└── scripts/
    ├── README.md
    ├── templates/
    │   ├── new-feature.md
    │   ├── bug-fix.md
    │   ├── refactor.md
    │   └── architecture.md
    └── checklists/
        ├── code-review.md
        ├── testing.md
        └── security.md
```

---

## 版本规划

### [4.1.0] - 规划中

#### 计划新增
- 🔧 **intent_analyzer 增强**：接入可选 LLM 语义解码，补充跨轮假设状态追踪
- 📊 **澄清效果度量**：定义「假设命中率 / 澄清轮次 / 返工率」等可量化指标
- 📚 **场景化示例库**：按业务域（电商/金融/SaaS）补充输入解码范例

#### 计划优化
- ♻️ **工具适配**：跟进 AGENTS.md / SKILL.md / MCP 规范的新变化
- ♻️ **检查清单**：与 ICP 停止条件、L2 证据门槛进一步联动

---

## 版本说明

### 语义化版本控制

本项目遵循语义化版本控制规范：

- **主版本号 (MAJOR)**：当你做了不兼容的 API 修改
- **次版本号 (MINOR)**：当你做了向下兼容的功能性新增
- **修订号 (PATCH)**：当你做了向下兼容的问题修正

### 变更类型

- ✨ **新增 (Added)**：新功能
- ♻️ **变更 (Changed)**：现有功能的变更
- 🗑️ **弃用 (Deprecated)**：即将移除的功能
- 🗑️ **移除 (Removed)**：已移除的功能
- 🐛 **修复 (Bug Fixes)**：错误修复
- 🔒 **安全 (Security)**：安全相关变更

---

*最后更新：2026年9月1日*