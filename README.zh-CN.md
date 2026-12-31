# 🪙 节流（Economize on Spending）· 跨模型极简通信层

> ✨ 让**任意大模型 / AI Agent** 用极简中文或英文回复：在公开样例与指定 tokenizer 下显著减少输出 token，同时优先保留事实、条件、范围与技术细节。

节流 是一个**模型无关（model-agnostic）**的极简通信 skill，提供中文和英文两个语言包（`SKILL.zh-CN.md` / `SKILL.en.md`）：删掉冗余表达、提高信息密度，让回复更短且可读；语义与安全保真始终优先于压缩率。

---

## 🌱 缘起

在 WorkBuddy 上用「蓝色大肥鱼」（DeepSeek 的戏称）时，一长串回复把 token 哗哗烧光，看着用量很心痛。于是动手做了这个 skill。开发过程中，刚好在 B 站刷到「原始人」（genshijin）超压缩通信的推广视频，受其「删冗余、留信息」思路启发，参考并迭代优化出这套更贴合中文、可跨任意大模型 / Agent 的规则——在公开样例和指定 tokenizer 下实测可显著减少输出 token，并用确定性回归用例持续校验语义边界。省下的 token，就是省下的钱和耐心。

---

## 🤖 适用的大模型与 Agent

节流 的规则是纯文本，因此**任何能读 system prompt / 规则文件 / SKILL.md 的 Agent 都能用**：

| Agent / 平台 | 接入方式 |
|---|---|
| **WorkBuddy** | 直接安装本 skill（`~/.workbuddy/skills/economize-on-spending/`） |
| **Claude Code / Claude.ai** | 规则贴进 `CLAUDE.md`，或建 `/compress` 类 slash command |
| **OpenAI Codex CLI** | 写入 `codex.md` / 项目 AGENTS 规则 |
| **Cursor / Windsurf** | 写入 `.cursorrules` / 项目 rules |
| **Gemini CLI** | 写入 `GEMINI.md` |
| **Aider** | 写入 `CONVENTIONS.md` 或 `.aider.conf.yml` |
| **任意 Chat / API** | 把对应语言包（`SKILL.zh-CN.md` / `SKILL.en.md`）作为 system prompt / 规则片段注入；`SKILL.md` 只是语言选择器 |

> 🔗 各平台迁移模板见 [`references/port-guide.md`](references/port-guide.md)。

---

## 📊 效果实测（公开样例 + 指定 tokenizer）

同一题「2026 主流 AI 论文方向」，用 Qwen2.5-0.5B 的 `tokenizer.json`（离线加载，不联网）实测：

| 版本 | token | 占比 |
|---|---|---|
| 正常中文 | 817 | 100% |
| 旧版节流 | 214 | 26% |
| **新版（结构规则）** | **87** | **11%（省 89%）** |

9 个关键事实（量化 / MoE / 57% / 水印 / AI4Science…）全部存活；该检查只验证关键词存在，不等同于语义无损。不同 tokenizer、模型和对话长度下占比会变化，可用 `scripts/ab_measure.py --tokenizer <tokenizer.json>` 复现（脚本还会输出规则包自身的 token 成本与摊薄所需回复次数）。

---

## 🎚️ 三档强度

| 档 | 做法 | 场景 |
|---|---|---|
| 温和 | 删客套/模糊/铺垫，留完整句 | 对外沟通 |
| 标准（默认） | 敬语全删、短句、符号表+结构规则 | 自己用 |
| 极限 | 仅关键词+箭头，缩写泛滥 | 内部速记 |

- 🎯 触发：`简短点` / `简洁` / `省点 token` / `压缩一下` / `别啰嗦` / `节流` / `节源`
- 🚪 解除：`恢复正常` / `别节流了` / `正常模式`
- 🔁 切档：`节流 温和|标准|极限`

---

## 🛡️ 安全护栏（自动恢复为正常中文）

遇以下情况，临时切回正常中文讲清楚，再回到节流：

- 💥 破坏性操作确认（`rm -rf` / `DROP TABLE` / `force push` / 格式化）
- ⚠️ 安全警告 / 漏洞提示
- 🧩 LaTeX / 复杂 SQL / 正则边界等技术歧义
- ❓ 用户困惑或追问

**绝不改写的**：代码、命令、术语、路径、错误原文、数值、否定/例外词、概率/置信度、条件、范围与步骤顺序。

---

## ✅ 本地验证

```bash
cd ~/.workbuddy/skills/economize-on-spending
python scripts/throttle_test.py        # 21 项确定性用例，全过即健康
python scripts/ab_measure.py --tokenizer PATH
# 或：TOKENIZER_PATH=PATH python scripts/ab_measure.py

python scripts/file_mode_test.py       # 唯一备份 + 原子替换的文件模式测试
python scripts/model_regression_test.py
python scripts/model_regression.py --self-check
```

### 模型级回归（本仓库未代跑）

`benchmarks/model_cases.jsonl` 有 15 条语料，覆盖事实、否定、范围、条件、数值、代码、步骤顺序和不确定性。`python scripts/model_regression.py --outputs DIR` 可校验至少两个模型的输出（`DIR/<模型>/<用例ID>.txt`）；只验证一个模型时需显式加 `--allow-single-model`。仓库不附带真实模型输出，CI 也不会调用模型，因此当前只声明确定性参照压缩器的验证结果；收集并评估真实模型输出前，不要声称跨模型语义保真。`scripts/safe_file_write.py` 是文件模式规则的已测试参考实现（唯一备份 → 校验 → 临时文件 → 原子替换；不覆盖既有备份）。

---

## 📄 License

MIT — 见 [LICENSE](LICENSE)。
