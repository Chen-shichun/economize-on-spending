# -*- coding: utf-8 -*-
"""A/B 实测：使用用户指定的本地 tokenizer 比较 token 数；结果仅代表该 tokenizer。"""
import argparse
import os

def load_tokenizer(path):
    try:
        from tokenizers import Tokenizer
    except ModuleNotFoundError:
        raise SystemExit(
            "缺少 tokenizers 依赖；请先运行: python -m pip install -r requirements.txt"
        )
    if not os.path.isfile(path):
        raise FileNotFoundError(f"tokenizer 不存在: {path}")
    return Tokenizer.from_file(path)

parser = argparse.ArgumentParser(description="Compare token counts with a local tokenizer.")
parser.add_argument("--tokenizer", default=os.environ.get("TOKENIZER_PATH"), help="tokenizer.json 路径，也可用 TOKENIZER_PATH")
args = parser.parse_args()
if not args.tokenizer:
    parser.error("请传 --tokenizer PATH 或设置 TOKENIZER_PATH；不上传文本到外部服务")
tok = load_tokenizer(args.tokenizer)

def n_tokens(t):
    return len(tok.encode(t).ids)

NORMAL = """基于 2026 年几大顶会（ICML / ICLR / AAAI / ACL / CVPR）和 arXiv 的论文数据透视，当前 AI 研究已经明显从「堆参数」转向「实用落地」，主流方向可以归纳为五大核心 + 几个新兴热点：

## 五大核心方向（2026 共识）

**1. 效率优先（Efficiency）** —— 论文占比最高（arXiv 上约 31%）。方向包括：
- 量化压缩（2–3 bit 量化）、剪枝、知识蒸馏
- MoE（混合专家）稀疏化、投机解码（speculative decoding）
- 线性注意力、状态空间模型（SSM）、Transformer 之外的混合架构（如 TransMamba）
- 目标：让前沿级模型跑在消费级显卡/手机上

**2. 推理能力（Reasoning）** —— ICLR 2026 热度第二。从「更长思维链」转向「更准、更高效」：
- Test-time compute（推理时多算、搜索、自校验）
- 强化学习引入后训练（RLHF/DPO 变体、RLP 预训练注入推理）
- 解决「过度思考 / 思考不足」的平衡推理
- 形式化验证（verifiable reasoning）

**3. 智能体崛起（Agentic AI）** —— 2026 最大爆发点。ICLR 2026 有 162 篇 agent 论文：
- 工具调用 / 函数调用（Tool Use）、多步规划
- 多智能体协作（自组织涌现、预算感知优化）
- 上下文工程（Context Engineering，替代简单历史堆叠）
- Agent 驱动科学发现（Agentic Science 在 Science/Nature 密集发表）

**4. 评估引领（Evaluation）** —— arXiv 上占比 57% 居首。核心驱动力从「造模型」转向「量模型」：
- 推理链路质量、长程任务规划、多模态深度的精细化评测
- 传统跑分范式已不适配新兴能力，评测体系本身成了前沿研究方向

**5. 安全筑基（Safety & Alignment）** —— 从「可选项」变「全生命周期标配」：
- 越狱攻击可迁移性、机器遗忘（Unlearning，如 BS 框架精准删有害知识）
- 用户级水印溯源（治深度伪造）
- 对齐、红队、合规治理框架

## 几个新兴热点

- **多模态统一**：单一模型原生处理文本+图像+视频+音频（取代流水线拼接）
- **世界模型 + 具身智能**：视频预测/物理感知生成 → 仿真训练策略迁移真实机器人（如 SP-VLA 准确率 66%→84.6%）
- **AI for Science**：蛋白设计、药物发现、材料、气象预测进入实用部署
- **时序/预测基础模型**：时间序列的 foundation model

## 一句话总结

2026 年 AI 论文的主旋律是：以高效推理为引擎、具身智能为载具、体系安全为边界，从「比跑分」迈入「比落地、比可信、比能干活」的高质量发展阶段。

如果你在做竞赛/科研方向选择，我会建议优先考虑 Agent + 推理 或 效率/量化 这两个交叉度高、资源门槛相对低、且中文机构（复旦、北大、上交）贡献突出的方向。"""

OLD_THROTTLE = """2026 主流 AI 论文 5 大方向：

1. **效率** → 量化/剪枝/MoE/线性注意力。让大模型 跑消费级硬件
2. **推理** → test-time compute、RL 后训练、可验证推理
3. **智能体** → 工具调用、多智能体协作、上下文工程（ICLR 162篇）
4. **评测** → arXiv 占 57%，从「造模型」转「量模型」
5. **安全** → 越狱防御、机器遗忘、水印溯源

新兴：多模态统一 / 世界模型+具身 / AI4Science / 时序基础模型。

主旋律：**高效推理为引擎、具身为载具、安全为边界**，比落地比可信。

竞赛向 建议：**Agent+推理** 或 **效率/量化**（中文机构贡献突出、门槛低）。"""

NEW_THROTTLE = """2026 主流 5 方向：
效率→量化/MoE/线性注意力；推理→test-time compute+RL；agent→工具调用/多体协作；
评测（arXiv 57%）；安全→遗忘/水印。
新兴：多模态统一/具身/AI4Science。
竞赛向：Agent+推理 或 效率量化（门槛低）。"""

EN_NORMAL = """This fix may reduce latency, but it should be validated in staging before production. Keep the command npm install, version 1.2.3, date 2026-10-17, and the --force flag unchanged."""
EN_THROTTLE = """This fix may reduce latency → should validate in staging before production. Keep npm install, version 1.2.3, 2026-10-17, --force unchanged."""

rows = [
    ("中文", "正常中文", NORMAL),
    ("中文", "旧节流(标准档)", OLD_THROTTLE),
    ("中文", "新节流(+结构规则)", NEW_THROTTLE),
    ("English", "Normal English", EN_NORMAL),
    ("English", "English throttle", EN_THROTTLE),
]
baseline = {
    "中文": n_tokens(NORMAL),
    "English": n_tokens(EN_NORMAL),
}
print(f"{'语言':<8}{'版本':<20}{'字符':>7}{'token':>8}{'vs同语言正常':>14}")
for lang, name, t in rows:
    n = n_tokens(t)
    print(f"{lang:<8}{name:<20}{len(t):>7}{n:>8}{n/baseline[lang]:>13.0%}")

# 语义保真 spot-check：只验证关键词仍在，不能证明语义无损
KEY_FACTS = ["量化", "MoE", "test-time compute", "RL", "57%", "水印", "agent", "AI4Science", "竞赛"]
EN_FACTS = ["may", "should", "before production", "npm install", "version 1.2.3", "2026-10-17", "--force"]
missing = [k for k in KEY_FACTS if k not in NEW_THROTTLE]
print()
print("中文关键事实存活检查:", "全部保留 ✅" if not missing else f"丢失: {missing}")
en_missing = [k for k in EN_FACTS if k not in EN_THROTTLE]
print("英文关键事实存活检查:", "全部保留 ✅" if not en_missing else f"丢失: {en_missing}")
print("说明：关键词检查≠语义无损；上表只比较回复文本，跨模型账单需用对应 tokenizer 复测。")

# 规则成本：语言包作为 system prompt / 规则注入也要花 token，会话内可复用
save_zh = n_tokens(NORMAL) - n_tokens(NEW_THROTTLE)
save_en = n_tokens(EN_NORMAL) - n_tokens(EN_THROTTLE)
for label, filename, save in (
    ("中文规则包", "SKILL.zh-CN.md", save_zh),
    ("English pack", "SKILL.en.md", save_en),
):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", filename)
    if not os.path.isfile(path):
        continue
    with open(path, encoding="utf-8") as fh:
        rule_tokens = n_tokens(fh.read())
    if save > 0:
        break_even = (rule_tokens + save - 1) // save
        note = f"按本样例每次省 {save} token，约需 {break_even} 次同规模回复抵消"
    else:
        note = "本样例未体现净节省"
    print(f"规则成本 {label} ({filename}): {rule_tokens} token；{note}")
