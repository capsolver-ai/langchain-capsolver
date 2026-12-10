# LangChain + CapSolver MCP examples

[![Demo repository](https://img.shields.io/badge/type-runnable%20demo-0A7BBB)](#repository-scope)
[![CI](https://github.com/capsolver-ai/langchain-capsolver/actions/workflows/ci.yml/badge.svg)](https://github.com/capsolver-ai/langchain-capsolver/actions/workflows/ci.yml)
[![License: ISC](https://img.shields.io/badge/license-ISC-green.svg)](LICENSE)

Run a LangChain agent that checks the CapSolver balance or reads a bundled inventory label through MCP.

> This repository contains examples only. There is no separate `langchain-capsolver` Python package or release lifecycle.

## Repository scope

The LangChain MCP adapter loads the server tools over standard input and output (stdio). Each run exposes one action to the model.

## Quick start

Use Python 3.11 or later and a CapSolver API key. The agent also needs an OpenAI key and a model that supports tool calls. Run these commands in a macOS or Linux shell.

```bash
git clone https://github.com/capsolver-ai/langchain-capsolver.git
cd langchain-capsolver
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Export `CAPSOLVER_API_KEY`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in the same shell. See [`.env.example`](.env.example) for the variable names.

Run `python examples/quickstart.py` to check the balance. Add `--read-label` to recognize a label. Both modes call the model. Label recognition may also incur a CapSolver charge.

## Troubleshooting

If the MCP server does not start, tools are missing, or you run into authentication or task errors, see the [CapSolver MCP troubleshooting guide](https://docs.capsolver.com/en/guide/mcp/troubleshooting/).

## Key integration code

```python
client = MultiServerMCPClient({"inventory": {"transport": "stdio", **server_params()}})
async with client.session("inventory") as session:
    adapter = Adapter(await load_mcp_tools(session))
```

See [`examples/quickstart.py`](examples/quickstart.py) for the complete example.

## What the MCP server provides

- Account balance and task schemas.
- Image recognition with a task ID for checking progress and retrieving the result.

## Project layout

```text
examples/quickstart.py   LangChain agent using CapSolver tools
examples/label_flow.py   MCP setup and result handling
requirements.txt         LangChain and MCP dependencies
tests/test_demo.py        Offline syntax and repository-scope checks
.github/workflows/ci.yml  Demo validation
```

## Documentation

- [Current MCP documentation](https://docs.capsolver.com/en/guide/mcp/overview/)
- [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents)

## Responsible use

Use CapSolver only in lawful, user-authorized, terms-compliant automation. Never commit API keys, cookies, tokens, proxy credentials, or private target data.

## Contributing and support

See [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md), and [SECURITY.md](SECURITY.md).

## License and attribution

Licensed under the [ISC License](LICENSE). LangChain and LangGraph are third-party projects. This repository is maintained by CapSolver and is not affiliated with or endorsed by LangChain.
