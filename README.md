# Mini Claude

Mini Claude is a command-line AI coding agent built with Python and the Groq API. It can inspect files, write files, and run Python scripts in the `calculator` workspace.

## Features

- Chat with the configured Qwen model through Groq.
- List workspace files and read file contents.
- Create or update files.
- Run Python scripts and receive their output.
- Pass `--verbose` to show additional tool-call details.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- A Groq API key

## Setup

Clone the repository and change into its directory:

```bash
git clone https://github.com/M3nnoun/mini-coding-agent.git
cd mini-coding-agent
```

Install the project dependencies:

```bash
uv sync
```

Create a `.env` file in the project root and add your Groq API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. The `.env` file is excluded from Git.

## Usage

Run the agent from the project root:

```bash
uv run python cli/mini_claude.py "List the files in the workspace"
```

Ask it to perform a task:

```bash
uv run python cli/mini_claude.py "Explain how the calculator app works"
```

Enable verbose output to see tool-call details:

```bash
uv run python cli/mini_claude.py --verbose "List the files in the workspace"
```

The agent's available tools operate in `calculator/`. Tool paths should be relative to that workspace. The model name is configured in `cli/lib/llm.py`.

## Project layout

```text
cli/
  mini_claude.py       Command-line entry point
  call_function.py     Maps model tool calls to Python functions
  lib/
    llm.py             Groq API and agent loop
    prompts.py         System prompt
    functions/         File and Python execution tools
calculator/            Workspace available to the agent
test_*.py              Tool-related test and example scripts
```
