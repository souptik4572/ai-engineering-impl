# boot-dev-ai-agent

A small command-line AI coding agent written in Python. You give it a request in plain English, and it works through it by listing files, reading them, writing them and running Python scripts until it has an answer.

It is based on the AI agent project from [Boot.dev](https://www.boot.dev). It works with OpenAI, or any other provider with an OpenAI-compatible chat completions API that supports tool calling.

> [!WARNING]
> This is a learning project, not a secure sandbox. The agent can overwrite files and run Python code on your machine without asking first. See [Safety](#safety) before using it.

## Setup

You need Python 3.13 or later, [uv](https://docs.astral.sh/uv/) and an API key for your provider.

1. Clone the repository and install the dependencies:

   ```bash
   git clone https://github.com/souptik4572/boot-dev-ai-agent.git
   cd boot-dev-ai-agent
   uv sync
   ```

2. Create a `.env` file in the project root:

   ```dotenv
   AI_API_KEY=your-api-key
   AI_MODEL=gpt-4.1-mini
   AI_BASE_URL=https://api.openai.com/v1
   ```

| Variable      | Required | Default                     | Purpose                      |
| ------------- | -------- | --------------------------- | ---------------------------- |
| `AI_API_KEY`  | Yes      | None                        | API key for your provider    |
| `AI_MODEL`    | No       | `gpt-4.1-mini`              | Model to use                 |
| `AI_BASE_URL` | No       | `https://api.openai.com/v1` | Base URL of the provider API |

`.env` is ignored by git, so your key stays out of the repository.

## Usage

Run the agent from the project root, with your request in quotes:

```bash
uv run main.py "How does the calculator render results to the console?"
```

Add `--verbose` to see the arguments and result of each tool call, plus token usage:

```bash
uv run main.py "Run the calculator tests and explain any failures" --verbose
```

Each run is a single request. The agent does not remember earlier runs.

## How it works

1. `main.py` sends your request to the model, along with the system prompt and the tool definitions.
2. If the model asks for tools, `call_function.py` runs them and the results are added to the conversation.
3. This repeats until the model replies without calling a tool. If that takes more than 20 rounds, the agent stops with an error.

The model can use four tools:

| Tool               | What it does                                                      |
| ------------------ | ----------------------------------------------------------------- |
| `get_files_info`   | Lists a directory, with file sizes                                |
| `get_file_content` | Reads a file, up to 10,000 characters                             |
| `write_file`       | Creates or overwrites a file, adding parent directories if needed |
| `run_python_file`  | Runs a `.py` file with optional arguments and a 30-second timeout |

The agent works inside `calculator/`, a small sample app for it to explore and change. To use a different directory, change `working_directory` in `call_function.py`. The round and character limits are in `config.py`.

## Project structure

```text
.
├── main.py             # Command-line entry point and agent loop
├── call_function.py    # Tool registry and dispatcher
├── prompts.py          # System prompt
├── config.py           # Limits
├── utils.py            # Message conversion helper
├── functions/          # Tool implementations and their schemas
├── calculator/         # Sample app the agent works on
└── test_*.py           # Manual check scripts for each tool
```

## Tests

Run the calculator's unit tests:

```bash
uv run calculator/tests.py
```

The `test_*.py` files in the project root are scripts that print each tool's output for you to check by eye. They do not need an API key:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_run_python_file.py
uv run test_write_file.py
```

`test_write_file.py` overwrites `calculator/lorem.txt` and `calculator/pkg/morelorem.txt`.

## Safety

The tools reject paths outside the working directory, such as `../` or `/bin`, but this is only a basic guard:

- Scripts started by `run_python_file` have your user account's full permissions, so they can reach files outside the working directory and use the network.
- Symbolic links are not resolved, so a link inside the working directory can lead outside it.
- Files are overwritten without confirmation or backup.

Commit your work before running the agent, and don't point it at anything you can't afford to lose.

## License

Licensed under the [Apache License 2.0](LICENSE).
