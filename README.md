# gpt-image-gen

A Claude Code skill for generating publication-quality **architecture diagrams and concept figures** for AI research papers using OpenAI's **gpt-image-2** model.

Prompt templates in this skill are adapted from [awesome-ai-research-writing](https://github.com/Leey21/awesome-ai-research-writing) — a community-curated collection of research writing prompts and agent skills. Highly recommended if you write academic papers with AI assistance.

---

## What this is for

- Architecture diagrams
- Method illustration figures
- Conceptual / pipeline figures

**Not for:** statistical plots, qualitative results, or any figure that must reflect real experiment data. Use matplotlib for those.

---

## Requirements

```bash
pip install requests
```

No other dependencies. `OPENAI_API_KEY` must be set; `OPENAI_BASE_URL` is optional (defaults to `https://api.openai.com/v1` and works with any OpenAI-compatible proxy).

---

## Quick start

```bash
export OPENAI_API_KEY="sk-..."
# Optional: use a compatible proxy
# export OPENAI_BASE_URL="https://your-proxy/v1"

# Interactive: paste prompt, then Ctrl+D
python gen_figure.py

# From a prompt file, landscape output (recommended for architecture diagrams)
python gen_figure.py --prompt prompt.txt --size 1536x1024 --out figures/arch.png
```

Output is saved as PNG. Default size is `1536x1024` (landscape).

---

## Prompt templates

See [`SKILL.md`](SKILL.md) for ready-to-use prompt templates in both English and Chinese, along with layout description format and color palette guidance.

The English template is recommended — community feedback confirms it produces better results with gpt-image-2.

---

## As a Claude Code skill

This directory is a [Claude Code skill](https://docs.anthropic.com/en/docs/claude-code/skills). Drop it into `.claude/skills/gpt-image-gen/` in your project and Claude will automatically load it when you ask to generate architecture diagrams.

```bash
# Install via openskills (if using the openskills ecosystem)
npx openskills install <this-repo>

# Or copy manually
cp -r gpt-image-gen /your-project/.claude/skills/
```

---

## Size reference

| Size | Aspect | Best for |
|------|--------|----------|
| `1536x1024` | Landscape | Architecture diagrams, pipelines |
| `1024x1024` | Square | Concept figures, comparisons |
| `1024x1536` | Portrait | Vertical flowcharts |

---

## License

MIT
