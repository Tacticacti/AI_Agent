# AI Code Assistant (ai-agent)

An intelligent, command-line AI coding assistant powered by the Google Gemini API (`gemini-2.5-flash`). This agent is capable of interacting with your local file system to inspect directories, read and write files, and execute Python scripts directly in a sandboxed working directory.

## Features

The agent is equipped with several tools that it can call autonomously to fulfill user requests:
* **List Files:** Inspect directories and view file sizes within the working environment.
* **Read Files:** Read and extract the contents of files (up to 10,000 characters).
* **Write Files:** Create or overwrite files directly from the chat interface.
* **Execute Python:** Run Python files and capture the `STDOUT` and `STDERR` to evaluate code functionality.

*Note: For security, all file operations are strictly contained within the designated working directory (default: `./calculator`).*

## Prerequisites

* **Python:** Version `3.12` or higher.
* **Package Manager:** The project includes a `uv.lock` file, indicating `uv` is the preferred package manager, though `pip` can also be used.
* **Gemini API Key:** You must have a valid API key from Google AI Studio.

## Installation
1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd ai_agent
   ```
2. **Install dependencies**:
    The project depends on `google-genai` and `python-dotenv`. If you are using `uv`:
   ```bash
   uv sync
   ```
   Or using `pip`:
   ```bash
   pip install google-genai==1.12.1 python-dotenv==1.1.0
   ```
3. **Set up Environment Variables**:
   Create a .env file in the root directory of the project and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage
Run the agent from the command line by passing your prompt as an argument to `main.py`.
```bash
python main.py "Please write a test for the calculator app"
```
**Options**
- `--verbose`: Enable verbose mode to see the internal tool calls, token usage, and step-by-step reasoning of the agent.
  
**Example:**
  ```bash
  python main.py "Run the main.py file in the calculator directory and tell me what happens" --verbose
  ```

## Project Structure
- `main.py`: The core loop of the application handling CLI arguments, API communication, and tool execution limits.
- `call_function.py`: Maps the LLM's function call requests to the actual Python functions.
- `config.py`: Contains global configuration variables like `MAX_CHARS`, `WORKING_DIR` (`./calculator`), and `MAX_ITERS`.
- `prompts.py`: Holds the system instructions that dictate the agent's behavior.
- `functions/`: Contains the isolated tool definitions:
  - `get_files_info.py`
  - `get_file_content.py`
  - `write_file.py`
  - `run_python_file.py`
- `calculator/`: The designated, sandboxed working directory containing sample application code that the agent can manipulate and test.
