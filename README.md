# LangChain + CapSolver Agent examples


> [!IMPORTANT]
> **Legacy integration examples.** This repository uses the retired `capsolver-agent` / `capsolver-core` packages. The examples below are historical references, not the current installation path.
>
> For new integrations, use the standalone [CapSolver MCP server](https://github.com/capsolver-ai/capsolver-mcp) and the current [Getting Started](https://docs.capsolver.com/en/guide/mcp/getting-started/), [Tools & Coverage](https://docs.capsolver.com/en/guide/mcp/tools-and-coverage/), and [Troubleshooting](https://docs.capsolver.com/en/guide/mcp/troubleshooting/) guides.
>
> `capsolver-mcp` is not a drop-in replacement for the Python imports shown below. These framework examples still need migration and validation before use with the new MCP server.


[![Demo repository](https://img.shields.io/badge/type-runnable%20demo-0A7BBB)](#repository-scope)
[![CI](https://github.com/capsolver-ai/langchain-capsolver/actions/workflows/ci.yml/badge.svg)](https://github.com/capsolver-ai/langchain-capsolver/actions/workflows/ci.yml)
[![License: ISC](https://img.shields.io/badge/license-ISC-green.svg)](LICENSE)

Runnable LangChain and LangGraph examples using the official `capsolver-agent` (retired) library.

> This repository contains examples only. There is no separate `langchain-capsolver` Python package or release lifecycle.

## Repository scope

The CapSolver Agent library already provides LangChain `BaseTool` implementations with typed inputs and async execution. This repository shows how to pass those tools to a LangChain agent; solving, errors, retries, and browser behavior remain in the shared CapSolver libraries.

## Quick start

Requirements: Python 3.10+, a CapSolver API key, and an OpenAI API key for the sample model.

```bash
git clone https://github.com/capsolver-ai/langchain-capsolver.git
cd langchain-capsolver
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Export the variables shown in [`.env.example`](.env.example), then run:

```bash
python examples/quickstart.py
```

## Key integration code

```python
from capsolver_agent.langchain_tools import get_langchain_tools
from langchain.agents import create_agent

agent = create_agent(
    model="openai:gpt-4.1-mini",
    tools=get_langchain_tools(),
    system_prompt="Use CapSolver only for authorized workflows.",
)
```

See [`examples/quickstart.py`](examples/quickstart.py) for a complete invocation.

## What the shared library provides

- Typed `SolveCaptchaTool`, `DetectCaptchasTool`, and `SolveOnPageTool` classes.
- Balance and capability tools.
- Consistent structured results from the same executor used by other frameworks.
- Optional browser-mode support through the shared SDK.

## Project layout

```text
examples/quickstart.py   LangChain agent using CapSolver tools
requirements.txt         Shared SDK repositories plus LangChain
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
