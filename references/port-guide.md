# 迁移到其它大模型 / Agent

节流 的规则是**纯文本**，因此任何能读 system prompt、规则文件或 SKILL.md 的 Agent 都能用。下面给出各平台的接入片段。核心规则只有一段，复制即用。

## 通用最小规则（可直接粘贴到任意 Agent）

> 简短回复，但语义与安全保真优先于压缩：删除客套、重复、无信息铺垫，结论前置，≥3 个并列项用列表或表格。保留事实、数字、单位、版本、日期、代码、命令、路径、URL、错误原文，以及否定、限定、例外、条件、概率/置信度、范围、建议力度和步骤顺序；不确定时保留原文。符号替换（因果→`→`、并列→`+`、选择→`/`、例如→`如`、大约→`≈`）只用于普通散文，代码、命令、URL、路径、数学/逻辑表达式、配置、日志和用户原文内一律不动。数字默认原样保留，金额、阈值、精度、统计值、单位、版本、日期、端口不改写。遇破坏性操作确认、安全警告、复杂 SQL/LaTeX/正则歧义、多步顺序或用户追问时，切回正常完整表达，完成后再恢复当前档位。分温和 / 标准 / 极限三档，默认标准；未明确要求简洁时不主动启用。

> 完整规则见语言包：中文用 [`SKILL.zh-CN.md`](../SKILL.zh-CN.md)，英文用 [`SKILL.en.md`](../SKILL.en.md)。根目录 `SKILL.md` 只是语言选择器，不含压缩规则。

---

## WorkBuddy（本仓库默认）

把本目录放到用户级 skills 即可：

```
~/.workbuddy/skills/economize-on-spending/
```

加载规则时按回复语言读取对应语言包（`SKILL.zh-CN.md` / `SKILL.en.md`），`SKILL.md` 只负责语言选择。

## Claude Code / Claude.ai

- 项目级：把上面「通用最小规则」或对应语言包追加到项目 `CLAUDE.md`
- 命令级：在 `~/.claude/commands/compress.md` 建 slash command，正文引用对应语言包（`SKILL.zh-CN.md` / `SKILL.en.md`）；`SKILL.md` 只是语言选择器

## OpenAI Codex CLI

写入项目 `codex.md` 或 AGENTS 规则文件，注入对应语言包（或上面的最小规则）。

## Cursor / Windsurf

- Cursor：写入项目 `.cursorrules` 或 `.cursor/rules/*.md`
- Windsurf：写入 `.windsurf/rules/*.md`

## Gemini CLI

写入项目 `GEMINI.md`。

## Aider

写入 `CONVENTIONS.md`，并在 `.aider.conf.yml` 里引用；或启动加 `--read CONVENTIONS.md`。

## 任意 Chat / API

将对应语言包（`SKILL.zh-CN.md` 或 `SKILL.en.md`）的正文作为 system prompt 片段注入即可；`SKILL.md` 只是语言选择器，不含压缩规则。无需任何插件。

---

## 触发词（可随平台改名）

- 中文：`简短点` / `简洁` / `省点 token` / `压缩一下` / `别啰嗦` / `节流` / `节源`
- 解除：`恢复正常` / `正常模式`
- 切档：`节流 温和|标准|极限`

> 不同模型对触发词的敏感度不同；若某模型不响应，可在其规则文件里把触发词写得更直白，例如「回复一律用极简中文」。
