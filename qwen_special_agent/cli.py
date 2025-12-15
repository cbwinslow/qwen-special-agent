"""
CLI interface for the Qwen Special Agent
"""

import argparse
import json
import sys
from pathlib import Path

# Add the parent directory to the path so we can import core
sys.path.insert(0, str(Path(__file__).parent.parent))

from qwen_special_agent.core import QwenSpecialAgent, AgentConfig


def main():
    parser = argparse.ArgumentParser(description="Qwen Special Agent - A specialized agent for Qwen Code projects")
    parser.add_argument("tool", nargs="?", help="Tool to execute")
    parser.add_argument("--config", "-c", help="Configuration file path")
    parser.add_argument("--output", "-o", help="Output file for results")
    parser.add_argument("--interactive", "-i", action="store_true", help="Run in interactive mode")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose logging")

    # Add arguments for different tools
    parser.add_argument("--path", help="Path for code analysis")
    parser.add_argument("--query", help="Search query")
    parser.add_argument("--file-extensions", "--ext", help="File extensions for search (comma-separated)")
    parser.add_argument("--max-depth", type=int, default=3, help="Maximum depth for search (default: 3)")
    parser.add_argument("--use-cwd", action="store_true", help="Use current working directory for search instead of project root")
    parser.add_argument("--task-name", help="Name for task creation")
    parser.add_argument("--task-description", help="Description for task creation")
    parser.add_argument("--project-type", help="Project type for setup (auto, go, nodejs)")
    parser.add_argument("--output-dir", help="Output directory for docs")

    args = parser.parse_args()

    # Set up logging based on verbosity
    if args.verbose:
        import logging
        logging.getLogger().setLevel(logging.DEBUG)

    # Create configuration
    config = AgentConfig()
    if args.config:
        config_path = Path(args.config)
        if config_path.exists():
            with open(config_path) as f:
                config_data = json.load(f)
                if "agent" in config_data:
                    agent_config = config_data["agent"]
                    config.name = agent_config.get("name", config.name)
                    config.description = agent_config.get("description", config.description)
                    config.capabilities = agent_config.get("capabilities", config.capabilities)
                    config.model = agent_config.get("model", config.model)

    agent = QwenSpecialAgent(config)

    if args.interactive:
        agent.run_interactive()
    elif args.tool:
        # Execute specific tool
        kwargs = {}
        if args.path:
            kwargs['path'] = args.path
        if args.query:
            kwargs['query'] = args.query
        if args.file_extensions:
            kwargs['file_extensions'] = args.file_extensions
        if args.max_depth:
            kwargs['max_depth'] = args.max_depth
        if args.use_cwd:
            kwargs['use_cwd'] = args.use_cwd
        if args.task_name:
            kwargs['task_name'] = args.task_name
        if args.task_description:
            kwargs['task_description'] = args.task_description
        if args.project_type:
            kwargs['project_type'] = args.project_type
        if args.output_dir:
            kwargs['output_dir'] = args.output_dir

        result = agent.execute_tool(args.tool, **kwargs)

        # Output result
        if args.output:
            with open(args.output, 'w') as f:
                json.dump(result, f, indent=2)
            print(f"Result written to {args.output}")
        else:
            print(json.dumps(result, indent=2))
    else:
        # Show available tools
        print(f"Qwen Special Agent - Available tools:")
        for tool_name in agent.tools.keys():
            print(f"  - {tool_name}")


if __name__ == "__main__":
    main()