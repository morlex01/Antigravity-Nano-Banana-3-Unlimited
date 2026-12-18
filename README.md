<div align="center">

# 🚀 Antigravity × Nano Banana 3 — Unlimited Studio

### One workspace. Endless creative workflows.

**Prompt smarter · Reuse context · Track budgets · Build repeatable image pipelines**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/) ![License: MIT](https://img.shields.io/badge/License-MIT-green.svg) ![Status](https://img.shields.io/badge/status-community%20toolkit-orange)

</div>

> [!IMPORTANT]
> **Unlimited means an extensible creative workflow, not unlimited Google credits.** This independent community project does **not** remove server-side quotas, unlock paid entitlements, or bypass provider security controls. Nano Banana 3 and Antigravity product names, model availability, API access, and pricing are controlled by their respective providers. No affiliation with Google.

## ✨ What is this?

A practical starter kit for planning AI visuals with **Antigravity + Nano Banana workflows**. It includes a prompt-building CLI, local run history, budget tracking, reusable presets, and guidance for connecting your own authorized image generation service.

The included CLI **does not generate images itself**. It produces structured prompts you can paste into a supported tool. This is intentional: avoid inventing undocumented endpoints or claiming access to an API that may not be available to your account.

## ⚡ Quick start

```bash
git clone https://github.com/morlex01/Antigravity-Nano-Banana-3-Unlimited.git
cd Antigravity-Nano-Banana-3-Unlimited
python3 studio.py --list-presets
python3 studio.py --preset product-shot --subject "transparent glass headphones" --output prompt.txt
python3 studio.py --preset character-sheet --subject "desert explorer with brass mask" --output sheet.txt
python3 studio.py --history
```

Python 3.10+ is required. **No third-party packages, API keys, or paid subscriptions are needed** for the included local tools.

## 🧰 Included features

| Feature | What it actually does |
|---|---|
| 🎨 Prompt Studio | Creates detailed, repeatable visual briefs |
| 🧩 Preset Library | Product shots, character turnarounds, cinematic frames, thumbnails, UI mockups |
| 🪙 Budget Tracker | Records *estimated* spend entered by the user, not official billing |
| 🗂️ Local History | Logs prompt metadata in local JSONL format |
| 🔐 Private by Default | No network calls, no telemetry, no credentials needed |
| 🧱 Provider Neutral | Use prompts with whichever image service your account legitimately supports |

## 🏁 5-minute workflow

1. Choose a preset and describe your subject.
2. Add composition, lighting and constraints.
3. Generate a `prompt.txt` with the CLI.
4. Paste the prompt into your authorized Antigravity / image creation environment.
5. Save image outputs and use `--history` to revisit prompt setups.

Example:

```bash
python3 studio.py \
  --preset cinematic \
  --subject "a pirate ship sailing through bioluminescent waves" \
  --style "stylized realism, high detail" \
  --aspect-ratio "16:9" \
  --avoid "text, watermark, blurry faces" \
  --estimated-cost 0.20 \
  --output pirate-scene.txt
```

The `--estimated-cost` value is your own estimate in USD. The CLI does not charge a payment method or query an account balance.

## 📦 Project map

```text
.
├── README.md
├── studio.py                 # no-dependency CLI
├── presets/
│   └── visual-presets.json   # five editable styles
├── docs/
│   ├── FAQ.md
│   └── WORKFLOWS.md
├── examples/
│   └── example-prompts.md
├── tests/
│   └── test_studio.py
├── .gitignore
└── LICENSE
```

## 🧠 Usage principles

**Make every request count.** Reuse a good composition. Change one variable at a time. Compare results before launching another expensive batch. Store only the minimum useful metadata; never paste secrets into prompts or logs.

**Understand the limits.** Local prompt reuse may reduce wasted attempts, but does not raise provider rate limits. Switching to another service is only possible when you have legitimate access to it and agree to its terms.

## 🧪 Test locally

```bash
python3 -m unittest discover -s tests -v
```

## 📚 Guides

- [Workflow ideas](docs/WORKFLOWS.md)
- [FAQ](docs/FAQ.md)
- [Ready-to-customize examples](examples/example-prompts.md)

## 🗺️ Roadmap

- [x] Local prompt builder
- [x] Reusable visual presets
- [x] History and estimated-cost recording
- [x] Unit tests
- [ ] Optional documented provider integrations
- [ ] Local image comparison gallery
- [ ] Batch job planner with user-configured budgets
- [ ] Community-contributed presets

## 🤝 Contribute

Contributions are welcome: more visual presets, improved prompt evaluation, tested integrations with public APIs, and clear documentation. Please avoid PRs that depend on private endpoints or suggest bypassing rate limits.

## ⚖️ License and trademark note

MIT licensed. This project is independent and is not affiliated with, endorsed by, or sponsored by Google. Product names belong to their respective owners.
