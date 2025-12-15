# Qwen Special Agent

A specialized agent for working with Qwen Code projects and the Qwen ecosystem.

## Overview

The Qwen Special Agent is designed to help with various tasks in Qwen Code projects, including:

- Code analysis and understanding
- Project setup and configuration
- Documentation generation
- Testing and build automation
- Task management
- Codebase search

## Features

- **Multi-language support**: Go, TypeScript, JavaScript, Python, Rust
- **Automatic project detection**: Detects Qwen project types automatically
- **Tool-based architecture**: Extensible tool system
- **Interactive mode**: Command-line interactive interface
- **JSON configuration**: Flexible configuration system
- **Performance optimized**: Includes timeouts and performance monitoring
- **Easy installation**: Simple setup process

## Installation

### Option 1: Direct execution
```bash
# Clone or download the repository
git clone <repository-url>
cd qwen-special-agent

# Make the CLI script executable and run directly
python3 -m qwen_special_agent.cli --help
```

### Option 2: Pip installation
```bash
# From source
pip install .

# Or directly from GitHub (when published)
pip install git+https://github.com/your-username/qwen-special-agent.git
```

### Option 3: Using the entry point
After installation with pip, you can use the command directly:
```bash
qwen-agent --help
```

## Usage

### Interactive Mode

Run the agent in interactive mode:

```bash
python3 -m qwen_special_agent.cli --interactive
# or if installed with pip:
qwen-agent --interactive
```

In interactive mode, you can execute tools like:

```
qwen-agent> get_project_info
qwen-agent> analyze_code path=./src
qwen-agent> run_tests
qwen-agent> status
```

### Direct Tool Execution

Execute specific tools directly:

```bash
# Get project information
python3 -m qwen_special_agent.cli get_project_info
# or
qwen-agent get_project_info

# Analyze a specific path
python3 -m qwen_special_agent.cli analyze_code --path ./src

# Search the codebase with specific file extensions
python3 -m qwen_special_agent.cli search_codebase --query "func main" --file-extensions ".go,.ts"

# Create a task
python3 -m qwen_special_agent.cli create_task --task-name "fix_bug" --task-description "Fix critical bug in main function"
```

### Available Tools

- `analyze_code`: Analyze code in the given path
- `setup_project`: Setup a Qwen project based on the type
- `generate_docs`: Generate documentation for the project
- `run_tests`: Run tests for the project
- `build_project`: Build the project
- `search_codebase`: Search the codebase for specific patterns
- `create_task`: Create a task in the project
- `get_project_info`: Get information about the current project

## Configuration

The agent can be configured using a JSON configuration file. Create a config file like this:

```json
{
  "agent": {
    "name": "my-qwen-agent",
    "version": "1.0.0",
    "description": "My customized Qwen agent",
    "capabilities": [
      "code_analysis",
      "project_setup",
      "documentation_generation",
      "testing_automation",
      "build_coordination",
      "task_management"
    ]
  }
}
```

Then use it with:
```bash
python3 -m qwen_special_agent.cli --config my_config.json get_project_info
```

## Performance & Optimization

The Qwen Special Agent includes several performance optimizations:

- **Timeouts**: All external operations (build, test, install) have timeouts to prevent hanging
- **Output limiting**: Large outputs are truncated to prevent memory issues
- **Result limiting**: Search results are limited to prevent overwhelming responses
- **Progress tracking**: Duration measurements for all operations
- **Proper error handling**: Graceful degradation when tools aren't available

## Integration with Qwen Code

This special agent is designed to work seamlessly with the Qwen Code ecosystem:

- Automatically detects Qwen project structures
- Integrates with existing tooling (Go, Node.js)
- Follows Qwen project conventions
- Supports the same languages and technologies as Qwen Code

## Examples

### Analyze a codebase:
```bash
python3 -m qwen_special_agent.cli analyze_code --path /path/to/qwen/project
```

### Generate documentation:
```bash
python3 -m qwen_special_agent.cli generate_docs --output ./docs
```

### Run all tests:
```bash
python3 -m qwen_special_agent.cli run_tests
```

### Search with specific file extensions:
```bash
python3 -m qwen_special_agent.cli search_codebase --query "import" --file-extensions ".py,.ts,.js"
```

## License

This project is licensed under the Apache 2.0 license.