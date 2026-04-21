# claude-api-course

Working through Anthropic's [Building with the Claude API](https://anthropic.skilljar.com/claude-with-the-anthropic-api/287818) course.

## Setup

Prereqs: Python 3.13+ and [`uv`](https://github.com/astral-sh/uv).

```bash
git clone https://github.com/LukeSmith25/claude-api-course.git
cd claude-api-course
uv sync
cp .env.example .env   # then paste your ANTHROPIC_API_KEY
```

Smoke test:

```bash
uv run python scripts/hello_claude.py
```

Jupyter (optional):

```bash
uv sync --extra notebooks
uv run jupyter lab
```

## Layout

```
claude_api_course/   shared helpers (load_client, etc.)
scripts/             small runnable examples
notebooks/           exploratory work
modules/             one folder per course section, filled in lesson by lesson
```

## Modules

| # | Topic |
|---|---|
| 01 | API fundamentals |
| 02 | Prompt configuration |
| 03 | Prompt evaluation |
| 04 | Prompt engineering |
| 05 | Tool use |
| 06 | RAG |
| 07 | Advanced features (caching, thinking, images, PDFs) |
| 08 | Model Context Protocol |
| 09 | Anthropic apps (Claude Code, Computer Use) |
| 10 | Agents and workflows |
