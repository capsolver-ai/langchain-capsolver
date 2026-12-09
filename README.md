# LangChain with CapSolver MCP

Use LangChain with CapSolver MCP for account balance checks and inventory label recognition. The example starts the standalone CapSolver MCP server over standard input and output (stdio).

## Quick start

Use Python 3.11 or later in the Python 3 series. From a macOS or Linux shell:

```bash
git clone https://github.com/capsolver-ai/langchain-capsolver.git
cd langchain-capsolver
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Export `CAPSOLVER_API_KEY` in your shell. Also set `OPENAI_API_KEY` and `OPENAI_MODEL` to use a model that supports tool calls. See [.env.example](.env.example) for the variable names. The script does not load that file automatically.

### Default run

Ask the model to call the balance tool. This is a read-only provider request. Model usage may incur charges.

```bash
.venv/bin/python examples/quickstart.py
```

### Live inventory example

The model calls a tool restricted to the bundled inventory image. The example checks the returned text against the image label. This mode submits a real image-recognition task and may incur a provider charge.

```bash
.venv/bin/python examples/quickstart.py --read-label
```

A successful recognition prints `State: ready`, `execution_mode: provider`, and the label text.

## How it works

The LangChain MCP adapter loads the server tools. The balance and inventory modes expose different actions to the model. The inventory action checks the image-to-text schema, submits the fixed input, and uses the same task ID if it needs to wait. The final model answer must contain the recognized label.

The live example uses ordinary printed labels. It does not verify third-party challenge acceptance. If a wait fails after a task ID is returned, check that task before starting another run.

## Files and support

- [Example files](examples/README.md)
- [Local tests](tests/)
- [CapSolver MCP getting started](https://docs.capsolver.com/en/guide/mcp/getting-started/)
- [Support](SUPPORT.md) and [contributing](CONTRIBUTING.md)
