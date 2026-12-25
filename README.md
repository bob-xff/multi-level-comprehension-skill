# Multi-level Comprehension Skill

> AI 智能体「输入深度理解 + 5级使用方法论 + 项目认知工程」- 适用于所有 AI 编程助手和编码智能体

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/Version-4.0.0-blue.svg)](https://github.com/bob-xff/multi-level-comprehension-skill)

## 📋 项目简介

这是一个完整的 AI 智能体使用方法论框架，最初基于「南吴NANWU」在抖音分享的「18天跑400个任务」实践总结，并持续吸收 2025–2026 年业界验证有效的工程实践（Context Engineering、Spec-Driven Development、交互式需求澄清、AGENTS.md 标准等），封装为可跨工具复用的 Skill。

**v4.0 核心升级：从「让 AI 理解项目」升级为「让 AI 深度解码使用者的输入 + 理解项目」双轮驱动。**
代码审查只能审「代码写得对不对」，审不出「需求理解得对不对」——方向错了，评审全绿也只是把错误实现打磨得更精致。v4.0 把「听懂人话」变成可执行工程步骤。

**核心特点：**
- 🧠 **输入深度理解协议（ICP，v4.0）** - 三层意图解码、7 槽位结构化、编号隐含假设清单、歧义分类与证据分级、自适应澄清强度 D0-D3、提问预算与停止条件、常见误读防线
- 🎯 **5 级使用框架** - 从基础代码生成到自主项目管理
- 🏗️ **项目认知工程（v3.0）** - 四大认知文件体系 + AGENTS.md 对接 + 指令层级 + 上下文构建器，让 AI 真正理解项目为什么存在
- 📋 **需求澄清协议** - 复述 → 隐含假设 → 阻塞性澄清（带推荐默认）→ 方案先行
- 🔍 **自我审查与证伪** - 交付前 AI 自审 + L2 证据门槛 + 质量门禁
- 📚 **完整文档** - 详细指南、输入理解指南、模板、ADR、检查清单
- 🛠️ **自动化工具** - 输入结构化分析、上下文构建、代码质量检查、自动化测试、项目初始化

## 🚀 快速开始

### 1. 安装 / 使用

```bash
# 克隆仓库
git clone https://github.com/bob-xff/multi-level-comprehension-skill.git
cd multi-level-comprehension-skill
```

**作为 Skill 使用：** 将 `.agents/skills/ai-agent-workflow` 复制到你的项目：

```bash
cp -r .agents/skills/ai-agent-workflow /path/to/your/project/.agents/skills/
```

### 2. 按输入清晰度选择工作流（v4.0）

| 档位 | 触发条件 | 做法 |
|---|---|---|
| **D0 直通** | 明确 + 局部 + 可逆 | 直接执行 → 自审 |
| **D1 轻量确认** | 较明确 + 有隐含假设 + 可逆 | 复述 + 假设清单，确认后执行 |
| **D2 结构化澄清** | 模糊 / 多文件 / 影响架构 | 完整 Clarify Protocol + 提问预算 |
| **D3 升级 / 证伪** | 不可逆操作，或连续 3 轮假设仍大幅变动 | 出方案 + 对抗式证伪，或建议最小 spike |

也可用工具快速评估输入清晰度：

```bash
python .agents/skills/ai-agent-workflow/scripts/tools/intent_analyzer.py "给用户中心加个手机号更新功能，简单点就行"
```

### 3. 选择合适的级别

| 级别 | 适用场景 | 复杂度 | 示例 |
|---|---|---|---|
| **第1级** | 快速原型、小功能 | 低 | 编写函数、代码片段 |
| **第2级** | 项目维护、Bug修复 | 中 | 重构代码、修复问题 |
| **第3级** | 功能模块开发 | 中高 | API接口、数据库操作 |
| **第4级** | 架构设计、系统优化 | 高 | 系统重构、性能优化 |
| **第5级** | 端到端功能交付 | 极高 | 完整项目开发 |

### 4. 使用工具

```bash
# 输入结构化分析（v4.0 新增）
python .agents/skills/ai-agent-workflow/scripts/tools/intent_analyzer.py "优化一下订单查询" --json

# 扫描项目，生成上下文包
python .agents/skills/ai-agent-workflow/scripts/tools/context_builder.py /path/to/your/project --output CONTEXT.md

# 代码质量检查 / 自动化测试 / 项目初始化
python .agents/skills/ai-agent-workflow/scripts/tools/code_quality_checker.py src/
python .agents/skills/ai-agent-workflow/scripts/tools/automated_tester.py unit tests/
python .agents/skills/ai-agent-workflow/scripts/tools/project_initializer.py my-project --type api --lang python --framework flask
```

## 📚 使用示例

### 示例 1：模糊输入 → 输入解码（v4.0 核心）

**用户输入：**「给用户中心加个手机号更新功能，简单点就行」

**AI 应先输出（而非直接写代码）：**

```
【三层意图】表层=新增手机号更新；情境=用户中心已有鉴权、面向公网；深层=安全换绑防恶意改绑
【7 槽位】目标=更新绑定手机号；范围=用户中心模块（不碰登录鉴权）；
          约束=沿用现有鉴权与统一错误处理；验收=缺失（需确认）；明确度=低 → D2
【隐含假设清单】
  H1 [待确认] 需短信验证码校验新手机号
  H2 [待确认] 新手机号被其他账号占用时拒绝并提示（产品常识，需求文档未写）
  H3 [待确认] 变更成功后通知旧手机号（安全提醒）
  H4 [待确认] 单租户，无需租户隔离
【阻塞性问题（带默认）】
  Q1 [可默认] 校验方式？A. 短信验证码（推荐）B. 密码校验 C. 不校验
  Q2 [可默认] 手机号被占用？A. 拒绝并提示（推荐）B. 触发账号合并
  Q3 [必须人工确认] 是否通知旧号码？A. 发提醒（推荐）B. 不发
```

H2 就是那个「产品认为是常识、需求没写、AI 也没问、上线两天后才被问住」的经典缺口。

### 示例 2：明确输入 → D0 直通

```
修复 src/auth.py 中的 SQL 注入漏洞，保持向后兼容，补充 pytest 单元测试。
```
目标、范围、约束、验收均明确 → 直接执行，交付前按自审清单检查。

### 示例 3：工具适配（Claude Code / Cursor / Codex）

```
# Claude Code / Codex：放一份 AGENTS.md 到项目根目录（导航 + 核心约束）
# Cursor：@src/services/auth.py @CONVENTIONS.md

请按 Clarify Protocol 执行：先复述目标+可观测行为+验收方式，列出编号隐含假设清单，
只提会改变实现方案的问题（每个带推荐默认）；我确认后再给方案，交付前附自审结果。
信息不足时直接告诉我缺什么，不要编造，也不要问能自己从代码查到的事实。
```

## 🛠️ 工具说明

| 工具 | 用途 | 关键能力 |
|---|---|---|
| `intent_analyzer.py` | ★ 输入结构化分析 | 7 槽位抽取、模糊词/歧义检测、清晰度评分、D0-D3 档位建议、生成解码工作单骨架（`--json` 支持） |
| `context_builder.py` | 项目上下文构建 | 扫描目录树、检测技术栈、读 Git 历史、生成上下文注入块与认知文件骨架 |
| `code_quality_checker.py` | 代码质量检查 | 格式 / 安全 / 质量检查，生成质量报告 |
| `automated_tester.py` | 自动化测试 | 单元 / 集成 / 性能测试，生成测试报告 |
| `project_initializer.py` | 项目初始化 | 创建结构、配置、文档模板、CI/CD |

详细用法见 `scripts/tools/README.md`。

## 📁 项目结构

```
multi-level-comprehension-skill/
├── .agents/
│   └── skills/
│       └── ai-agent-workflow/
│           ├── SKILL.md                          # 主技能文件（v4.0 方法论核心）
│           ├── README.md                         # 技能使用说明
│           ├── CHANGELOG.md                      # 版本变更日志
│           ├── assets/
│           │   └── quick-reference.md           # 快速参考卡
│           ├── references/
│           │   ├── input-comprehension.md       # ★ 输入深度理解指南（v4.0 新增）
│           │   ├── detailed-guide.md            # 详细指南
│           │   ├── project-brief-template.md    # 项目认知文件模板（四件套）
│           │   ├── adr-template.md              # 架构决策记录模板
│           │   ├── tool-adaptation.md           # 工具适配详细指南
│           │   ├── quality-metrics.md           # 质量指标体系
│           │   └── team-collaboration.md        # 团队协作指南
│           └── scripts/
│               ├── README.md                    # 脚本说明
│               ├── templates/                   # 提示词模板
│               │   ├── clarify-intent.md       # ★ 输入解码工作单（v4.0 新增）
│               │   ├── new-feature.md
│               │   ├── bug-fix.md
│               │   ├── refactor.md
│               │   └── architecture.md
│               ├── checklists/                  # 检查清单
│               │   ├── code-review.md
│               │   ├── testing.md
│               │   └── security.md
│               └── tools/                       # 辅助工具
│                   ├── README.md
│                   ├── intent_analyzer.py       # ★ 输入结构化分析（v4.0 新增）
│                   ├── context_builder.py
│                   ├── code_quality_checker.py
│                   ├── automated_tester.py
│                   └── project_initializer.py
├── README.md                                    # 本文件
├── LICENSE                                      # MIT 许可证
└── .gitignore
```

## 🎯 适用工具

遵循 `AGENTS.md` / `SKILL.md` 开放标准，适用于几乎所有 AI 编程工具：

- **终端 / 云端智能体**：Claude Code、OpenAI Codex、Devin、OpenHands、Gemini CLI、Amp、OpenCode、Qoder、Trae CLI
- **IDE 集成**：Cursor、GitHub Copilot、Windsurf、JetBrains AI Assistant、Amazon Q Developer、Sourcegraph Cody、Kiro、Qoder、Trae
- **代码补全**：Tabnine、Codeium、Supermaven、Tabby、Continue.dev
- **对话式 AI**：Claude、GPT、Gemini、DeepSeek、Microsoft Copilot
- **开源 / 本地**：Aider、DeepSeek Coder、StarCoder、CodeLlama、Goose
- **以及任何未来出现的新工具**

## 📖 文档

- [主技能文件 SKILL.md](.agents/skills/ai-agent-workflow/SKILL.md)
- [输入深度理解指南](.agents/skills/ai-agent-workflow/references/input-comprehension.md) ★ v4.0
- [快速参考卡](.agents/skills/ai-agent-workflow/assets/quick-reference.md)
- [输入解码工作单模板](.agents/skills/ai-agent-workflow/scripts/templates/clarify-intent.md) ★ v4.0
- [详细指南](.agents/skills/ai-agent-workflow/references/detailed-guide.md)
- [项目认知文件模板](.agents/skills/ai-agent-workflow/references/project-brief-template.md)
- [工具适配详细指南](.agents/skills/ai-agent-workflow/references/tool-adaptation.md)
- [质量指标体系](.agents/skills/ai-agent-workflow/references/quality-metrics.md)
- [团队协作指南](.agents/skills/ai-agent-workflow/references/team-collaboration.md)
- [辅助工具说明](.agents/skills/ai-agent-workflow/scripts/tools/README.md)

## 🤝 贡献

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证

本项目基于 MIT 许可证开源 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- 感谢「南吴NANWU」提供的实践总结
- 感谢 2025–2026 年 Context Engineering / Spec-Driven Development / 交互式需求澄清 / AGENTS.md 等开放方法论与社区实践
- 感谢所有使用者的反馈和建议

---

**最后更新：** 2026年12月
**版本：** v4.0.0（输入深度理解版）
