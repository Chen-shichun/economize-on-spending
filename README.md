# 🪙 节流 (Economize on Spending) · Cross-Model Minimal-Communication Layer

> ✨ Make LLM / AI agent replies concise in Chinese or English while preserving semantic boundaries and technical information.

Economize on Spending is a model-agnostic compression skill. Load only the language pack you need to reduce prompt and retrieval cost.

## 🌐 Language packs and token-efficient loading

The root SKILL.md is a small selector. Load exactly one pack when possible:

| Need | Load |
|---|---|
| Chinese replies | SKILL.zh-CN.md |
| English replies | SKILL.en.md |
| Mixed Chinese + English | both files |

The English pack preserves uncertainty words (may, might, should), conditions, scope, code, commands, identifiers, numbers, and safety warnings. The Chinese pack applies the equivalent Chinese rules. This split avoids pulling unused language instructions into the prompt.

---

## 🌱 Background

This skill was born from token pain: while using "Blue Fat Fish" (a playful nickname for DeepSeek) on WorkBuddy, long-winded replies burned through tokens fast and it hurt to watch the usage climb. So I started building Economize on Spending. While working on it, I happened to see a Bilibili promo video about "原始人" (genshijin), an ultra-compression communication skill. Inspired by its "drop fluff, keep info" idea, this project evolved into language-specific, model-agnostic rules. Reported savings are benchmark results, not guarantees; semantic fidelity takes priority.

---

## 🤖 Supported LLMs & Agents

The rules are plain text, so **any agent that can read a system prompt / rules file / SKILL.md can use it**:

| Agent / Platform | How to enable |
|---|---|
| **WorkBuddy** | Install this skill directly (`~/.workbuddy/skills/economize-on-spending/`) |
| **Claude Code / Claude.ai** | Paste rules into `CLAUDE.md`, or make a `/compress` slash command |
| **OpenAI Codex CLI** | Write into `codex.md` / project AGENTS rules |
| **Cursor / Windsurf** | Write into `.cursorrules` / project rules |
| **Gemini CLI** | Write into `GEMINI.md` |
| **Aider** | Write into `CONVENTIONS.md` or `.aider.conf.yml` |
| **Any Chat / API** | Inject the language pack (`SKILL.zh-CN.md` / `SKILL.en.md`) as a system-prompt fragment; `SKILL.md` is only the selector |

> 🔗 Per-platform migration templates: [`references/port-guide.md`](references/port-guide.md).

---

## 📊 Measured effect (not an estimate)

Same prompt "2026 mainstream AI paper directions", measured with the offline Qwen2.5-0.5B `tokenizer.json` (no network access):

| Version | tokens | share |
|---|---|---|
| Normal Chinese | 817 | 100% |
| Old throttle | 214 | 26% |
| **New (structural rules)** | **87** | **11% (89% saved)** |

All 9 key facts (quantization / MoE / 57% / watermark / AI4Science…) are present; this spot-check only verifies keyword survival, not semantic equivalence. Ratios vary with tokenizer, model and conversation length. Reproduce with `python scripts/ab_measure.py --tokenizer <path>`; the script also reports the token cost of each language pack and how many replies it takes to amortize.

---

## 🎚️ Three intensity levels

| Level | Behavior | Use case |
|---|---|---|
| Gentle | Drop pleasantries/vagueness/lead-ins, keep full sentences | External communication |
| Standard (default) | Drop honorifics, short sentences, symbols + structure rules | Personal use |
| Extreme | Keywords + arrows only, heavy abbreviations | Internal notes |

- 🎯 Trigger: `简短点` / `简洁` / `省点 token` / `压缩一下` / `别啰嗦` / `节流` / `节源`
- 🚪 Exit: `恢复正常` / `正常模式`
- 🔁 Switch: `节流 温和|标准|极限`

---

## 🛡️ Safety guardrails (auto-revert to normal Chinese)

Temporarily revert to normal Chinese, then resume throttling, when:

- 💥 Destructive-operation confirmation (`rm -rf` / `DROP TABLE` / `force push` / format)
- ⚠️ Security warning / vulnerability notice
- 🧩 Technical ambiguity (LaTeX / complex SQL / regex boundaries)
- ❓ User looks confused or asks again

**Never altered**: code, commands, terms, paths, raw errors, numbers, negation/exception words.

---

## ✅ Local verification

```bash
cd ~/.workbuddy/skills/economize-on-spending
python scripts/throttle_test.py        # 21 deterministic checks
python scripts/ab_measure.py --tokenizer PATH
# or: TOKENIZER_PATH=PATH python scripts/ab_measure.py

python scripts/file_mode_test.py       # unique backup + atomic replace safety
python scripts/model_regression_test.py
python scripts/model_regression.py --self-check
```

### Model-level regression (not run here)

`benchmarks/model_cases.jsonl` has 15 cases covering facts, negation, scope, conditions, numbers, code, order and uncertainty. `python scripts/model_regression.py --outputs DIR` evaluates outputs from at least two models (`DIR/<model>/<case_id>.txt`); add `--allow-single-model` to declare a single-model check. No live model outputs are bundled and CI does not call models, so the repository only claims deterministic reference-compressor verification; collect and evaluate real model outputs before claiming cross-model semantic fidelity.

`scripts/safe_file_write.py` is the tested reference helper for the file-mode rule (unique backup -> verify -> temporary file -> atomic replace; existing backups are never overwritten).

---

## 📄 License

MIT — see [LICENSE](LICENSE).
