# llm-vuto

[LLM](https://llm.datasette.io/) plugin providing access to **Vuto 2** (`vuto-2`) via [Vuto](https://vuto.ai)'s OpenAI-compatible API (`https://vuto.ai/v2`).

## Installation

Install directly from GitHub into the same environment as `llm`:

```bash
llm install git+https://github.com/vuto-ai/llm-vuto
```

## Configuration

Create an API key at [vuto.ai/console/keys](https://vuto.ai/console/keys), then configure it with `llm keys set` or via the `VUTO_API_KEY` environment variable:

```bash
llm keys set vuto
# Paste your Vuto API key
```

Or export it in your shell:

```bash
export VUTO_API_KEY="your_vuto_api_key"
```

## Usage

Run prompts with `vuto-2` (or alias `vuto`):

```bash
llm -m vuto-2 "Write a minimal retry loop in Python with exponential backoff."
```

Streamed responses, image attachments (`-a image.png`), JSON schemas (`--schema`), and tool calling are enabled out of the box across Vuto 2's 524,288-token context window (`$1/1M` input, `$0.03/1M` cached input, `$4/1M` output).

## Links

- Website: https://vuto.ai
- API keys: https://vuto.ai/console/keys
- Developer docs: https://vuto.ai/developers
- Pricing: https://vuto.ai/pricing
