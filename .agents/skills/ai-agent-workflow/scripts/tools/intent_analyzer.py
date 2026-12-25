#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""输入结构化分析器（Intent Analyzer）— ai-agent-workflow v4.0.

把一段自然语言需求初步拆成 ICP 的 7 个槽位，识别模糊词/歧义信号，
给出清晰度评分与自适应澄清档位（D0-D3）建议，并生成解码工作单骨架。

设计定位：启发式辅助工具，用于「把该问的问出来、把该查的标出来」，
不能替代语义理解。最终意图以 AI 解码 + 使用者确认为准。

用法:
    python intent_analyzer.py "给用户中心加个手机号更新功能，简单点就行"
    python intent_analyzer.py --file request.txt
    python intent_analyzer.py --json "修复登录接口 SQL 注入，保持向后兼容"
    echo "优化一下订单查询" | python intent_analyzer.py
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from typing import Dict, List, Tuple

# ---- 词表：可按团队业务扩充 -------------------------------------------------

ACTION_VERBS = [
    "实现", "新增", "添加", "增加", "加个", "加", "创建", "建立", "编写", "写",
    "做个", "做", "修复", "修正", "改", "修改", "改错", "重构", "优化", "改进",
    "删除", "移除", "设计", "支持", "接入", "集成", "迁移", "升级",
    "排查", "定位", "分析", "测试", "验证", "封装", "调整", "处理", "整理",
]

FILE_PATTERN = re.compile(
    r"(?:@|#file:\s*)?[\w\-./\\]+\.(?:py|js|ts|tsx|jsx|java|go|rs|rb|php|c|cpp|h|sql|yaml|yml|json|md|sh)\b"
    r"|(?:/[a-zA-Z_][\w/]*){2,}"
)

CONSTRAINT_KEYWORDS = [
    "兼容", "向后兼容", "不改", "不能改", "禁止", "不要", "不许", "必须",
    "遵循", "规范", "约定", "性能", "QPS", "并发", "安全", "加密", "鉴权",
    "权限", "幂等", "事务", "回滚", "依赖", "不引入", "API 不变", "接口不变",
    "合规", "敏感", "脱敏", "日志", "异常", "边界", "超时", "重试",
]

ACCEPTANCE_KEYWORDS = [
    "测试", "单测", "单元测试", "集成测试", "pytest", "jest", "用例",
    "验收", "通过", "覆盖率", "响应", "耗时", "指标", "成功率", "<", ">",
    "毫秒", "ms", "秒", "sla", "99.", "全绿", "跑通",
]

PRIORITY_KEYWORDS = [
    "优先", "先", "最重要", "首要", "次要", "简单", "最小改动", "快速",
    "临时", "先不做", "暂不", "以后", "v2", "二期", "只要", "就行",
]

# 模糊词 → 歧义类型 → 建议澄清的问题
VAGUE_SIGNALS: List[Tuple[List[str], str, str]] = [
    (["优化", "改进", "提升", "改善"], "目标歧义",
     "「优化」具体指哪个可量化指标（延迟/吞吐/成本/可读性）？不变量是什么？"),
    (["简单", "就行", "快速", "弄一下", "处理一下", "搞一下"], "边界歧义",
     "「简单」是否允许跳过高风险分支（唯一性/鉴权/并发/失败语义）的确认？"),
    (["和", "一样", "类似", "参照", "参考"], "行为歧义",
     "「和 X 一样」具体指哪些维度一样、哪些维度不一样？"),
    (["比如", "例如", "像", "之类", "等等", "一些", "各种"], "边界歧义",
     "这些是举例还是穷举？同类未在例子中的边界路径如何处理？"),
    (["好用", "稳定", "高效", "合理", "优雅", "适当", "尽量", "大概", "差不多", "可能"],
     "验收歧义", "如何客观判断达成？请给出可观测行为或验收标准。"),
    (["完善", "加强", "全面", "整体"], "范围歧义",
     "改动范围边界在哪？哪些文件/模块明确不碰？"),
]

# 隐含假设触发词 → 需要显性化的常见假设
ASSUMPTION_TRIGGERS: List[Tuple[List[str], str]] = [
    (["接口", "api", "注册", "登录", "更新", "修改", "删除"], "鉴权归属：是否沿用现有鉴权？谁能调用？"),
    (["手机号", "邮箱", "用户名", "订单号", "唯一", "账号"], "唯一性冲突：重复时拒绝、合并还是覆盖？"),
    (["更新", "修改", "写入", "扣减", "变更", "支付"], "失败语义：部分失败是否回滚？是否需要幂等？"),
    (["并发", "高并发", "限流", "秒杀", "批量"], "数据规模与并发量级？单实例还是分布式？"),
    (["用户", "租户", "组织", "权限"], "单租户还是多租户？是否需要租户隔离？"),
    (["通知", "短信", "邮件", "推送", "回调"], "外部依赖失败时如何处理（重试/降级/告警）？"),
    (["数据", "表", "字段", "迁移", "数据库"], "是否允许 schema 变更？历史数据如何兼容？"),
]


@dataclass
class Analysis:
    raw_input: str
    slots: Dict[str, Dict[str, str]] = field(default_factory=dict)
    vague_signals: List[Dict[str, str]] = field(default_factory=list)
    assumption_prompts: List[str] = field(default_factory=list)
    clarity_score: int = 0
    tier: str = ""
    tier_reason: str = ""
    suggested_questions: List[str] = field(default_factory=list)


def _contains(text: str, words: List[str]) -> List[str]:
    low = text.lower()
    hits = [w for w in words if w.lower() in low]
    # 去掉被其他命中词包含的短词（如「加个」命中时不再重复显示「加」）
    return [w for w in hits if not any(w != other and w in other for other in hits)]


def _extract_slots(text: str) -> Dict[str, Dict[str, str]]:
    """启发式抽取 7 槽位，返回 {槽位: {content, status}}."""
    slots: Dict[str, Dict[str, str]] = {}

    actions = _contains(text, ACTION_VERBS)
    slots["目标 Outcome"] = {
        "content": "、".join(actions) if actions else "（未识别到明确动作动词）",
        "status": "已明确" if actions and len(text) >= 12 else "需推断",
    }

    files = FILE_PATTERN.findall(text)
    slots["范围 Scope"] = {
        "content": "、".join(sorted(set(files))) if files else "（未指明文件/模块，需补充或由 AI 检索）",
        "status": "已明确" if files else "缺失",
    }

    constraints = _contains(text, CONSTRAINT_KEYWORDS)
    slots["约束 Constraints"] = {
        "content": "、".join(constraints) if constraints else "（未显式给出约束）",
        "status": "已明确" if constraints else "需推断",
    }

    slots["上下文 Context"] = {
        "content": "（由 AI 从 AGENTS.md / 认知文件 / 代码库检索补充）",
        "status": "缺失",
    }

    acceptance = _contains(text, ACCEPTANCE_KEYWORDS)
    slots["验收 Acceptance"] = {
        "content": "、".join(acceptance) if acceptance else "（未给出可复现验收标准）",
        "status": "已明确" if acceptance else "缺失",
    }

    priority = _contains(text, PRIORITY_KEYWORDS)
    slots["优先级 Priority"] = {
        "content": "、".join(priority) if priority else "（未显式给出）",
        "status": "已明确" if priority else "需推断",
    }

    return slots


def _detect_vague(text: str) -> Tuple[List[Dict[str, str]], List[str]]:
    signals: List[Dict[str, str]] = []
    questions: List[str] = []
    for words, category, question in VAGUE_SIGNALS:
        hits = _contains(text, words)
        if hits:
            signals.append({
                "hits": "、".join(hits),
                "category": category,
                "question": question,
            })
            questions.append(question)
    return signals, questions


def _assumption_prompts(text: str) -> List[str]:
    prompts: List[str] = []
    for words, prompt in ASSUMPTION_TRIGGERS:
        if _contains(text, words):
            prompts.append(prompt)
    return prompts


def _score_and_tier(
    text: str, slots: Dict[str, Dict[str, str]], vague: List[Dict[str, str]]
) -> Tuple[int, str, str]:
    """清晰度评分（0-100）与 D0-D3 档位建议。"""
    score = 50
    score += min(20, len(text) // 5)                      # 信息量
    score += 10 if slots["范围 Scope"]["status"] == "已明确" else 0
    score += 10 if slots["约束 Constraints"]["status"] == "已明确" else 0
    score += 15 if slots["验收 Acceptance"]["status"] == "已明确" else 0
    score -= 12 * len(vague)                              # 模糊词惩罚
    score = max(0, min(100, score))

    irreversible = bool(_contains(text, ["删除", "批量", "发布", "上线", "生产", "清库", "drop", "迁移生产"]))
    multi = bool(_contains(text, ["模块", "系统", "全流程", "端到端", "多个", "跨", "重构"])) or (
        len(slots["范围 Scope"]["content"].split("、")) >= 3
    )

    if irreversible:
        return score, "D3", "涉及不可逆/高风险操作，先出方案 + 对抗式证伪，必要时人工确认后再执行"
    if score < 55 or len(vague) >= 3 or multi:
        return score, "D2", "需求模糊或影响面较大，走完整 Clarify Protocol + 提问预算"
    if score < 78 or vague:
        return score, "D1", "需求较明确但有隐含假设，至少复述 + 假设清单确认后执行"
    return score, "D0", "需求明确、范围局部且可逆，可直接执行并交付前自审"


def analyze(text: str) -> Analysis:
    result = Analysis(raw_input=text)
    result.slots = _extract_slots(text)
    result.vague_signals, sig_questions = _detect_vague(text)
    result.assumption_prompts = _assumption_prompts(text)
    score, tier, reason = _score_and_tier(text, result.slots, result.vague_signals)
    result.clarity_score = score
    result.tier = tier
    result.tier_reason = reason

    questions = list(sig_questions)
    if result.slots["验收 Acceptance"]["status"] == "缺失":
        questions.append("完成标准是什么？谁验、跑什么命令、看什么指标？")
    if result.slots["范围 Scope"]["status"] == "缺失":
        questions.append("涉及哪些文件/模块？哪些明确不碰？")
    # 去重并限流到 ≤5（提问预算）
    seen = set()
    deduped = []
    for q in questions:
        if q not in seen:
            seen.add(q)
            deduped.append(q)
    result.suggested_questions = deduped[:5]
    return result


def to_markdown(r: Analysis) -> str:
    lines = [
        "# 输入解码工作单（自动生成骨架）",
        "",
        "> 由 `intent_analyzer.py` 启发式生成，仅供辅助；最终意图以 AI 解码 + 使用者确认为准。",
        "",
        "## 0. 原始输入",
        "```",
        r.raw_input,
        "```",
        "",
        f"## 清晰度评估：{r.clarity_score}/100 → 建议档位 {r.tier}",
        f"- 理由：{r.tier_reason}",
        "",
        "## 1. 输入结构化（7 槽位）",
        "| 槽位 | 初步识别 | 状态 | 需 AI 补充 |",
        "|---|---|---|---|",
    ]
    for name, info in r.slots.items():
        lines.append(f"| {name} | {info['content']} | {info['status']} | |")
    lines += ["", "## 2. 隐含假设清单（编号摊开，逐条请使用者确认）"]
    if r.assumption_prompts:
        for i, p in enumerate(r.assumption_prompts, 1):
            lines.append(f"- H{i} [待确认] {p}")
    else:
        lines.append("- H1 [待确认] 默认边界处理 / 失败语义 / 鉴权归属（请 AI 结合代码库补全）")
    lines += ["", "## 3. 歧义信号与本轮阻塞性问题（≤5 问，带推荐默认）"]
    if r.vague_signals:
        lines.append("| 命中模糊词 | 歧义类别 |")
        lines.append("|---|---|")
        for s in r.vague_signals:
            lines.append(f"| {s['hits']} | {s['category']} |")
        lines.append("")
    if r.suggested_questions:
        for i, q in enumerate(r.suggested_questions, 1):
            lines.append(f"- Q{i} {q}")
    else:
        lines.append("- 未检测到明显阻塞性歧义，可直接进入方案先行。")
    lines += [
        "",
        "## 4. 停止条件（三条同时成立才动手）",
        "- [ ] 目标已确定",
        "- [ ] 可观测行为已确定",
        "- [ ] 验收方式已确定",
        "",
        "---",
        "*完整方法论见 `references/input-comprehension.md`*",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="输入结构化分析器（ICP 辅助工具）"
    )
    parser.add_argument("text", nargs="?", help="需求描述文本")
    parser.add_argument("--file", help="从文件读取需求描述")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read().strip()
    elif args.text:
        text = args.text.strip()
    elif not sys.stdin.isatty():
        text = sys.stdin.read().strip()
    else:
        parser.print_help()
        return 1

    if not text:
        print("错误：输入为空", file=sys.stderr)
        return 1

    r = analyze(text)
    if args.json:
        print(json.dumps(asdict(r), ensure_ascii=False, indent=2))
    else:
        print(to_markdown(r))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
