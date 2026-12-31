# AI Engineer Course

My working repository for learning AI engineering, from a first chat completion to agents that call tools. It started with the [Scrimba AI Engineer Path](https://scrimba.com/ai-engineer-path-c02v) and now also holds projects from Boot.dev and ChaiCode, plus some of my own.

> **Work in progress.** Projects are added and changed as I learn. Some are finished, some are single-script experiments, and some are placeholders. See [Projects](#projects) for the state of each one and [Known issues](#known-issues) for what doesn't work yet.

## Contents

- [Projects](#projects)
- [Requirements](#requirements)
- [Getting the code](#getting-the-code)
- [Running the projects](#running-the-projects)
- [Environment variables](#environment-variables)
- [Known issues](#known-issues)
- [Next steps](#next-steps)
- [Adding a project](#adding-a-project)
- [License](#license)

## Projects

Each folder is independent, with its own dependencies and its own `.env`. There is nothing to install at the root.

| Folder | What it is | Stack | Status |
| --- | --- | --- | --- |
| [`ai-backend`](#ai-backend) | Scripts covering the basics of the OpenAI API | Node.js | In progress |
| [`ai-app`](#ai-app) | Frontend for the course work | React, TypeScript, Vite | Starter template only |
| [`boot-dev-ai-agent`](#boot-dev-ai-agent) | Coding agent built step by step with function calling | Python, uv | In progress |
| [`chaicode-ai-python`](#chaicode-ai-python) | Weather agent using web search | Python, uv | In progress |

[`CLAUDE_AI_ENGINEER_MENTOR.md`](CLAUDE_AI_ENGINEER_MENTOR.md) is the prompt I use to have an AI assistant act as a mentor and set exercises for each lecture.

## Requirements

- [Node.js](https://nodejs.org/) and npm for the JavaScript projects. I use Node.js 24.
- [uv](https://docs.astral.sh/uv/) for the Python projects. It installs the right Python version if you don't have it.
- An OpenAI API key, or a key for another provider with an OpenAI-compatible API where the project supports it. Running the scripts uses paid API calls.
- [Docker](https://www.docker.com/), only if you want to run Ollama from `chaicode-ai-python`.

## Getting the code

```bash
git clone https://github.com/souptik4572/scrimba-ai-engineer-course.git
cd scrimba-ai-engineer-course
```

## Running the projects

The commands in each section start from the root of this repository. Create the project's `.env` first, as described in [Environment variables](#environment-variables).

### ai-backend

Standalone scripts, each showing one concept. The prompts are written in the code, so edit the file to try a different one.

```bash
cd ai-backend
npm install
node streamMessages.js
```

| Script | What it shows |
| --- | --- |
| `index.js` | A basic chat completion, with separate handling for authentication and provider errors |
| `openAiApi.js` | Limiting output tokens, and handling an unknown model (the model name is set to `gpt-50`) |
| `multipleMessages.js` | A follow-up question, made by sending the earlier messages again |
| `streamMessages.js` | Printing a response as it is generated |
| `responsesApi.js` | The Responses API, with plain text input and then with a system message and a search tool |
| `weatherAgent.js` | Asking about live weather without any tools, the starting point for a weather agent |
| `utils.js` | Shared client, system message and `makeAIRequest` helper, not meant to be run directly |

`npm start` runs `index.js`, and `npm run dev` runs it again on every change. The Markdown and text files in this folder are saved model outputs and prompts.

### ai-app

This is still the default Vite template with the React Compiler enabled. It isn't connected to `ai-backend`, which has no HTTP server yet. It needs no `.env`.

```bash
cd ai-app
npm install
npm run dev
```

`npm run build` type-checks and builds the app, and `npm run lint` runs ESLint.

### boot-dev-ai-agent

A command-line agent that lets a model work with files through function calling.

```bash
cd boot-dev-ai-agent
uv run main.py "What files are in the pkg folder?" --verbose
```

`--verbose` also prints the prompt and the token counts.

The model can request four functions:

| Function | Purpose |
| --- | --- |
| `get_files_info` | List a folder, with file sizes |
| `get_file_content` | Read a file, up to 10,000 characters (`MAX_CHARS` in `config.py`) |
| `write_file` | Create or overwrite a file |
| `run_python_file` | Run a Python file with optional arguments and a 30-second limit |

**Current state:** the functions work, and the model can choose one, but the agent only prints the call it asked for. It doesn't run the function or send the result back yet.

Each function takes a working directory and rejects paths outside it. This is a basic check, not a sandbox: it doesn't resolve symbolic links, and a Python file started by `run_python_file` can access anything your user account can.

`calculator/` is a small sample app for the agent to work on. To try the functions without an API key, run the test scripts, which print results for you to read:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_run_python_file.py
uv run test_write_file.py
```

`test_write_file.py` overwrites `calculator/lorem.txt` and `calculator/pkg/morelorem.txt`.

### chaicode-ai-python

`weather_agent.py` asks for the current weather in New York City, using the Responses API with OpenAI's built-in web search. Its system prompt describes a Start, Plan, Action, Observe loop, but the script makes a single request and has no loop of its own.

```bash
cd chaicode-ai-python
uv run weather_agent.py
```

The folder also has a Docker Compose file that runs [Ollama](https://ollama.com/) on port 11434 for local models. The script doesn't use it yet.

```bash
docker compose up -d
```

## Environment variables

Create a `.env` file inside the project's folder, not at the root. The variable names differ between projects. Git ignores `.env` files in this repository, so keep your keys there and out of the code.

**`ai-backend/.env`**

```env
# index.js and weatherAgent.js
OPENAI_API_KEY=your_key
OPENAI_AI_MODEL=gpt-4.1-mini

# All other scripts, which work with any OpenAI-compatible provider
AI_URL=https://api.openai.com/v1
AI_KEY=your_key
AI_MODEL=gpt-4.1-mini
```

**`boot-dev-ai-agent/.env`**

```env
# Despite the name, this must be an OpenAI key unless you set OPENAI_BASE_URL
OPENROUTER_API_KEY=your_key

# Optional, defaults to gpt-4.1-mini
OPENAI_MODEL=gpt-4.1-mini

# To use OpenRouter, add this and choose one of its model names
# OPENAI_BASE_URL=https://openrouter.ai/api/v1
```

**`chaicode-ai-python/.env`**

```env
OPENAI_API_KEY=your_key

# Optional, defaults to gpt-5.4-nano
OPENAI_AI_MODEL=gpt-5.4-nano
```

## Known issues

- **`ai-backend/multipleMessages.js` doesn't start.** It uses a default import, but `marked` only has named exports. After that is fixed, `DOMPurify.sanitize` will also fail, because DOMPurify needs a DOM such as [jsdom](https://github.com/jsdom/jsdom) in Node.js.
- **The second request in `ai-backend/responsesApi.js` is likely to be rejected.** It uses the tool type `web-search`, while the OpenAI API expects `web_search`.
- **`boot-dev-ai-agent` doesn't run the functions the model asks for**, as described [above](#boot-dev-ai-agent).

## Next steps

- [ ] Run the requested functions in `boot-dev-ai-agent` and return the results to the model in a loop
- [ ] Give `weatherAgent.js` a tool for live weather data
- [ ] Add an HTTP API to `ai-backend` and connect `ai-app` to it
- [ ] Add `.env.example` files to the projects that don't have one

## Adding a project

1. Create a folder at the root with its own dependencies.
2. Add an `.env.example` listing the variables it needs, without real keys.
3. Add a row to the [Projects](#projects) table and a section under [Running the projects](#running-the-projects).
4. Update [Known issues](#known-issues) and [Next steps](#next-steps) if they are affected.

## License

[MIT](LICENSE)
