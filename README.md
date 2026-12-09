# LangChain with CapSolver MCP

Give a LangChain agent one CapSolver action at a time through the Model Context Protocol (MCP). Start by asking the agent to check your balance, then try recognizing a bundled inventory label. The example checks that the agent includes the recognized text in its final answer.

| Run mode | What it does | Service usage |
| --- | --- | --- |
| Default | Read the CapSolver account balance through the agent. | Live model call, no recognition task. |
| `--read-label` | Recognize one bundled inventory label. | Live model and image recognition. |

Model calls and image recognition may incur charges. [View the runnable example](examples/quickstart.py).

## Quick start

The example starts the MCP server as a local process and communicates over standard input and output (stdio). No MCP server URL is required.

Use Python 3.11 or later in the Python 3 series. Run the commands below in a macOS or Linux shell.

```bash
git clone https://github.com/capsolver-ai/langchain-capsolver.git
cd langchain-capsolver
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Set `CAPSOLVER_API_KEY`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in the current shell. Choose an OpenAI model that supports tool calls. [`.env.example`](.env.example) lists the variable names. The script reads exported shell variables and does not load this file automatically. Keep real keys out of Git.

### Check the account balance

```bash
.venv/bin/python examples/quickstart.py
```

The agent calls the balance tool and prints `CapSolver balance:` followed by the amount. This verifies the model and MCP connection together.

### Read an inventory label

```bash
.venv/bin/python examples/quickstart.py --read-label
```

LangChain loads the tools through its MCP adapter. The selected action checks the image-to-text schema and reads one label. The example checks the result against the source filename and checks the agent's final answer.

For example, a matching result for `Paper.png` produces:

```text
State: ready execution_mode: provider Text: paper
```

The selected image can change between runs.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `Missing configuration` | Export the named variable in the same shell as the run command. |
| The model request fails | Check access to the model named in `OPENAI_MODEL` and confirm that it supports tool calls. |
| Waiting for recognition fails after a task ID is returned | Keep the task ID and check the existing task before running again. A new run can submit another billable task. |

## Tests and source

Run the local checks from the repository root. They do not submit paid recognition tasks.

```bash
.venv/bin/python -m unittest discover -s tests -v
```

- [Example files](examples/README.md) and [sample images](examples/samples/)
- [MCP connection and result handling](examples/label_flow.py)
- [CapSolver MCP setup guide](https://docs.capsolver.com/en/guide/mcp/getting-started/)
- [Support](SUPPORT.md) and [contributing](CONTRIBUTING.md)
