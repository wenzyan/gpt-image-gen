---
name: gpt-image-gen
description: "Generate publication-quality architecture diagrams and conceptual figures for academic papers using OpenAI gpt-image-2. Use when user says \"生成架构图\", \"画示意图\", \"generate architecture diagram\", \"paper figure\", \"gpt image\", or needs AI-generated illustrations for research papers."
argument-hint: [description-or-method-summary]
allowed-tools: Bash(*), Read, Write, Edit
---

# gpt-image-gen: Generate Research Figures via gpt-image-2

Generate publication-quality architecture diagrams and concept illustrations using OpenAI's **gpt-image-2** model.

**Scope:** Architecture diagrams, method illustrations, conceptual figures — where no real data is available.
**Not for:** Statistical plots, qualitative results, or any figure that must reflect actual experiment data. Use matplotlib scripts for those.

---

## Constants

| Field | Value |
|-------|-------|
| `OPENAI_API_KEY` | env var — required |
| `OPENAI_BASE_URL` | env var — default `https://api.openai.com/v1` |
| Model | `gpt-image-2` |
| Default size | `1024x1024` (square) |
| Landscape | `1536x1024` — recommended for architecture diagrams |
| Portrait | `1024x1536` |
| Timeout | `180s` — image generation can take 90–120s; do not use shorter timeouts |

---

## Step 0: Pre-flight Check

```bash
# Check required env var
if [ -z "$OPENAI_API_KEY" ]; then
    echo "ERROR: OPENAI_API_KEY not set"
    echo "Set it: export OPENAI_API_KEY='your-key'"
    exit 1
fi

BASE_URL="${OPENAI_BASE_URL:-https://api.openai.com/v1}"
echo "Using base URL: $BASE_URL"

# Create output directory
mkdir -p figures/ai_generated
```

---

## Step 1: Run the Script

Use `gen_figure.py` (lives alongside this skill file):

```bash
# From a prompt file (recommended)
python .claude/skills/gpt-image-gen/gen_figure.py \
    --prompt prompt.txt \
    --size 1536x1024 \
    --out figures/ai_generated/arch.png

# Interactive: paste prompt, then Ctrl+D
python .claude/skills/gpt-image-gen/gen_figure.py
```

**Must use `requests` library** (`pip install requests`). Do NOT use `urllib.request` (long-connection bug drops connections before generation completes) or the `openai` SDK (may reject custom base URLs).

---

## Step 2: Write the Prompt

> Prompts below are sourced from [awesome-ai-research-writing](https://github.com/Leey21/awesome-ai-research-writing) with minor adaptations.

### Option A: English Template (recommended for gpt-image-2)

Community feedback confirms English prompts produce better results with this model.

```
You are an expert Scientific Illustrator for top-tier AI conferences (NeurIPS/CVPR/ICML).
Your task is to generate a professional illustration (main figure for the paper) based on
a research paper abstract and methodology.

**Abstract:**
[paste your abstract]

**Methodology:**
[paste your methodology]

**Visual Style Requirements:**
1. Style: Flat vector illustration, clean lines, academic aesthetic. Similar to DeepMind/OpenAI papers.
2. Layout: Organized flow (Left-to-Right, Top-to-Bottom, Circular). Group components logically.
3. Color Palette: Professional pastel tones. White background. No gradients, no shadows.
4. Text Rendering: MUST include legible English labels for key modules/equations (e.g., "Encoder", "Loss").
5. Negative Constraints: NO photorealistic photos, NO messy sketches, NO unreadable text, NO 3D artifacts.

**Generation Instruction:**
Highlight the core novelty. Ensure connection logic is clear and scientifically accurate.
```

### Option B: Chinese Template

```
# Role
你是一位世界顶尖的学术插画专家，专注于为计算机视觉与人工智能领域的顶级会议
（如 CVPR, NeurIPS, ICLR）绘制高质量、直观且美观的论文架构图。

# Task
请阅读我提供的【论文方法描述】，首先深刻理解其核心机制、模块组成和数据流向。
然后，基于你的理解，设计并绘制一张专业的学术架构图。

# Visual Constraints
1. 风格基调：扁平化矢量插画，参考 DeepMind / OpenAI 论文美学。背景纯白色。
2. 色彩体系：严格使用淡色系 / 柔和色调。禁用鲜艳饱和色。
3. 内容与布局：清晰的模块和数据流箭头。
4. 文字规范：图中所有文字必须使用英文。清晰易读的文本标签。禁止长句子、段落、复杂公式。
5. 禁止事项：无逼真照片感、无草图线条、无难辨文本、无 3D 阴影瑕疵。

# Input Methodology
[在此处粘贴你的论文摘要 + 方法部分描述]
```

### Layout Description Format

Describe components row by row using `-->` for arrows:

```
ROW 1: [box A, color] --> [box B, color, subtitle "..."] --> splits:
        upper path: [box C] --> [output X]
        lower path: [box D] --> [output Y]
ROW 2: (label "Train Only") [box E] --> [box F]
ROW 3 (dashed lines up from ROW 2): [loss box 1] [loss box 2] [loss box 3]
```

### Color Palette (project standard)

```
Encoder:        fill #E6EEF8  border #56739C   (pale blue / blue)
Segmentation:   fill #EBF4E4  border #91AC82   (pale green / green)
Auxiliary:      fill #FDEDE0  border #C3865A   (pale orange / orange)
Uncertainty:    fill #C1BCDC  border #9A93C5   (pale lavender / purple)
Loss boxes:     fill white    border #192D54   (navy) or #504394 (indigo)
Input / misc:   fill #ECECEC  border #909498   (light grey)
Emphasis:       #192D54 (navy) or #504394 (indigo)
```

### Prompt Length Guidelines

| Length | Expected generation time | Notes |
|--------|--------------------------|-------|
| < 200 words | < 100s | Safe |
| 200–600 words | ~100–115s | Usually fine |
| > 600 words | May exceed limit | Trim or split across images |

---

## What gpt-image-2 Does Well

- Clean flat box-and-arrow diagrams
- Color-coded multi-row layouts
- Labeled boxes with subtitle text
- Dashed vs solid arrow distinction
- Callout / annotation boxes
- Simple icons inside boxes (stacked layers, arrows)

## What It Cannot Reliably Do

- Precise mathematical notation (LaTeX formulas render poorly)
- Exact pixel-level alignment
- Complex overlapping elements
- Reproducing a specific existing figure
- Photo-realistic elements

---

## Gotchas

- **Use `requests`, not `urllib` or `openai` SDK.** Long-lived connections (90s+) drop silently with urllib; the openai SDK may reject custom base URLs.
- **Set timeout to 180s minimum.** Complex diagrams can take 95–115s to render.
- **English prompts outperform Chinese prompts** with gpt-image-2. Use the English template above.
- **Landscape `1536x1024` is strongly recommended** for architecture diagrams — gives the model more horizontal space to lay out pipeline components.
- **Do not generate figures from val/test results.** This tool is only for architecture/concept diagrams where no data substitute exists.
