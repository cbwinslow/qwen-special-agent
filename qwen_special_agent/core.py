"""
Core implementation of the Qwen Special Agent
"""

import os
import sys
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
import time
import logging


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class AgentConfig:
    """Configuration for the special agent"""
    name: str = "qwen-special-agent"
    description: str = "A special agent for Qwen Code ecosystem"
    capabilities: List[str] = None
    model: str = "qwen2.5"

    def __post_init__(self):
        if self.capabilities is None:
            self.capabilities = [
                "code_analysis",
                "project_setup",
                "documentation_generation",
                "testing_automation",
                "build_coordination"
            ]


class QwenSpecialAgent:
    """A special agent designed to work with Qwen Code projects"""

    def __init__(self, config: AgentConfig = None):
        self.config = config or AgentConfig()
        self.project_root = self._find_project_root()
        self.tools = self._initialize_tools()
        self._start_time = time.time()

    def _find_project_root(self) -> Optional[Path]:
        """Find the root of a Qwen project by looking for key files"""
        current_path = Path.cwd()
        for parent in [current_path] + list(current_path.parents):
            # Look for key Qwen project files
            if any((
                (parent / "go.mod").exists() and (parent / "main_ai_tui.go").exists(),
                (parent / "package.json").exists() and (parent / "packages/cli").exists(),
                (parent / ".qwen").exists(),
                (parent / "qwen-code").exists()
            )):
                return parent
        return Path.cwd()

    def _initialize_tools(self) -> Dict[str, callable]:
        """Initialize the tools available to this special agent"""
        return {
            "analyze_code": self._analyze_code,
            "setup_project": self._setup_project,
            "generate_docs": self._generate_docs,
            "run_tests": self._run_tests,
            "build_project": self._build_project,
            "search_codebase": self._search_codebase,
            "create_task": self._create_task,
            "get_project_info": self._get_project_info
        }

    def _analyze_code(self, path: str, **kwargs) -> Dict[str, Any]:
        """Analyze code in the given path"""
        start_time = time.time()
        try:
            path_obj = Path(path)
            if not path_obj.exists():
                return {"error": f"Path {path} does not exist"}

            # For now, just count files and lines
            file_count = 0
            line_count = 0

            for file_path in path_obj.rglob("*"):
                if file_path.is_file() and file_path.suffix in ['.go', '.ts', '.js', '.py', '.rs', '.tsx', '.jsx', '.md']:
                    file_count += 1
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            line_count += len(f.readlines())
                    except:
                        continue

            duration = time.time() - start_time
            return {
                "path": str(path_obj),
                "file_count": file_count,
                "line_count": line_count,
                "analysis_complete": True,
                "duration_seconds": round(duration, 2)
            }
        except Exception as e:
            return {"error": str(e)}

    def _setup_project(self, project_type: str = "auto", **kwargs) -> Dict[str, Any]:
        """Setup a Qwen project based on the type"""
        start_time = time.time()
        try:
            if project_type == "auto":
                # Auto-detect project type
                if (self.project_root / "go.mod").exists():
                    project_type = "go"
                elif (self.project_root / "package.json").exists():
                    project_type = "nodejs"
                else:
                    project_type = "unknown"

            results = {
                "project_type": project_type,
                "setup_steps": [],
                "completed": True,
                "duration_seconds": 0
            }

            if project_type == "go":
                # Go project setup
                if (self.project_root / "go.mod").exists():
                    result = subprocess.run(
                        ["go", "mod", "tidy"],
                        cwd=self.project_root,
                        capture_output=True,
                        text=True,
                        timeout=60  # Add timeout to prevent hanging
                    )
                    if result.returncode == 0:
                        results["setup_steps"].append("Go modules updated successfully")
                    else:
                        results["setup_steps"].append(f"Go modules error: {result.stderr}")
                else:
                    results["setup_steps"].append("No go.mod found")

            elif project_type == "nodejs":
                # Node.js project setup
                if (self.project_root / "package.json").exists():
                    # Check if node_modules already exists to avoid unnecessary install
                    if not (self.project_root / "node_modules").exists():
                        result = subprocess.run(
                            ["npm", "install"],
                            cwd=self.project_root,
                            capture_output=True,
                            text=True,
                            timeout=300  # 5 minute timeout
                        )
                        if result.returncode == 0:
                            results["setup_steps"].append("Node.js dependencies installed")
                        else:
                            results["setup_steps"].append(f"Node.js install error: {result.stderr}")
                    else:
                        results["setup_steps"].append("Node.js dependencies already installed")
                else:
                    results["setup_steps"].append("No package.json found")

            results["duration_seconds"] = round(time.time() - start_time, 2)
            return results
        except subprocess.TimeoutExpired:
            return {"error": f"Setup process timed out after {kwargs.get('timeout', 60)} seconds"}
        except Exception as e:
            return {"error": str(e)}

    def _generate_docs(self, output_dir: str = "./docs", **kwargs) -> Dict[str, Any]:
        """Generate documentation for the project"""
        start_time = time.time()
        try:
            output_path = Path(output_dir)
            output_path.mkdir(exist_ok=True)

            # Basic documentation structure
            doc_files = []

            # Generate README if it doesn't exist
            readme_path = output_path / "README.md"
            if not readme_path.exists():
                readme_content = f"""# Documentation for Qwen Project

This documentation was auto-generated by the Qwen Special Agent.

- Project root: {self.project_root}
- Agent capabilities: {', '.join(self.config.capabilities)}

## Project Structure

Generated on: {self._get_timestamp()}
"""
                readme_path.write_text(readme_content)
                doc_files.append(str(readme_path))

            # Generate tools documentation
            tools_path = output_path / "tools.md"
            tools_content = f"""# Available Tools

This project has access to the following tools:

{chr(10).join([f"- {tool}" for tool in self.tools.keys()])}
"""
            tools_path.write_text(tools_content)
            doc_files.append(str(tools_path))

            duration = time.time() - start_time
            return {
                "documentation_files": doc_files,
                "generated": len(doc_files),
                "output_dir": str(output_path),
                "duration_seconds": round(duration, 2)
            }
        except Exception as e:
            return {"error": str(e)}

    def _run_tests(self, test_type: str = "all", **kwargs) -> Dict[str, Any]:
        """Run tests for the project"""
        start_time = time.time()
        try:
            results = {"test_type": test_type, "results": [], "duration_seconds": 0}

            if (self.project_root / "go.mod").exists():
                # Run Go tests with timeout
                try:
                    result = subprocess.run(
                        ["go", "test", "./...", "-v"],
                        cwd=self.project_root,
                        capture_output=True,
                        text=True,
                        timeout=120  # 2 minute timeout
                    )
                    results["results"].append({
                        "type": "go_tests",
                        "returncode": result.returncode,
                        "stdout": result.stdout[:1000],  # Limit output size
                        "stderr": result.stderr[:500],   # Limit output size
                        "truncated": len(result.stdout) > 1000 or len(result.stderr) > 500
                    })
                except subprocess.TimeoutExpired:
                    results["results"].append({
                        "type": "go_tests",
                        "error": "Tests timed out after 120 seconds"
                    })

            if (self.project_root / "package.json").exists():
                # Run Node.js tests with timeout
                try:
                    result = subprocess.run(
                        ["npm", "test"],
                        cwd=self.project_root,
                        capture_output=True,
                        text=True,
                        timeout=120  # 2 minute timeout
                    )
                    results["results"].append({
                        "type": "nodejs_tests",
                        "returncode": result.returncode,
                        "stdout": result.stdout[:1000],  # Limit output size
                        "stderr": result.stderr[:500],   # Limit output size
                        "truncated": len(result.stdout) > 1000 or len(result.stderr) > 500
                    })
                except subprocess.TimeoutExpired:
                    results["results"].append({
                        "type": "nodejs_tests",
                        "error": "Tests timed out after 120 seconds"
                    })

            results["duration_seconds"] = round(time.time() - start_time, 2)
            return results
        except Exception as e:
            return {"error": str(e)}

    def _build_project(self, **kwargs) -> Dict[str, Any]:
        """Build the project"""
        start_time = time.time()
        try:
            results = {"build_results": [], "duration_seconds": 0}

            if (self.project_root / "go.mod").exists():
                # Build Go project
                try:
                    # Create build directory
                    build_dir = self.project_root / "build"
                    build_dir.mkdir(exist_ok=True)

                    result = subprocess.run(
                        ["go", "build", "-o", str(build_dir / "ai-tui"), "./..."],
                        cwd=self.project_root,
                        capture_output=True,
                        text=True,
                        timeout=120  # 2 minute timeout
                    )
                    results["build_results"].append({
                        "type": "go_build",
                        "returncode": result.returncode,
                        "stdout": result.stdout[:500],
                        "stderr": result.stderr[:500],
                        "truncated": len(result.stdout) > 500 or len(result.stderr) > 500
                    })
                except subprocess.TimeoutExpired:
                    results["build_results"].append({
                        "type": "go_build",
                        "error": "Build timed out after 120 seconds"
                    })

            if (self.project_root / "package.json").exists():
                # Build Node.js project
                try:
                    result = subprocess.run(
                        ["npm", "run", "build"],
                        cwd=self.project_root,
                        capture_output=True,
                        text=True,
                        timeout=300  # 5 minute timeout
                    )
                    results["build_results"].append({
                        "type": "nodejs_build",
                        "returncode": result.returncode,
                        "stdout": result.stdout[:500],
                        "stderr": result.stderr[:500],
                        "truncated": len(result.stdout) > 500 or len(result.stderr) > 500
                    })
                except subprocess.TimeoutExpired:
                    results["build_results"].append({
                        "type": "nodejs_build",
                        "error": "Build timed out after 300 seconds"
                    })

            results["duration_seconds"] = round(time.time() - start_time, 2)
            return results
        except Exception as e:
            return {"error": str(e)}

    def _search_codebase(self, query: str, file_extensions: str = None, max_depth: int = 3, use_cwd: bool = False, **kwargs) -> Dict[str, Any]:
        """Search the codebase for specific patterns with optimization"""
        start_time = time.time()
        try:
            # Default to common code extensions if not specified
            if file_extensions is None:
                extensions = ['.go', '.ts', '.js', '.py', '.rs', '.tsx', '.jsx', '.md', '.yaml', '.yml']
            else:
                # Convert comma-separated string to list
                extensions = [ext.strip() if ext.startswith('.') else f'.{ext.strip()}' for ext in file_extensions.split(',')]

            results = []

            # Use current working directory if use_cwd is True, otherwise use project_root
            search_path = Path.cwd() if use_cwd else self.project_root
            logger.debug(f"Searching in path: {search_path}")

            # First, find all files with the specified extensions (with timeout)
            for ext in extensions:
                try:
                    # Find files first with a short timeout
                    find_cmd = f'find "{search_path}" -maxdepth {max_depth} -name "*{ext}" -type f'
                    find_result = subprocess.run(
                        find_cmd,
                        capture_output=True,
                        text=True,
                        timeout=2,  # 2 second timeout for find command
                        shell=True
                    )

                    if find_result.returncode == 0 and find_result.stdout.strip():
                        files = find_result.stdout.strip().split('\n')

                        # Remove empty entries
                        files = [f for f in files if f.strip()]

                        # Limit to first 10 files to avoid searching too many
                        files = files[:10]

                        # Then search within these files for the query
                        for file_path in files:
                            try:
                                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                    lines = f.readlines()
                                    for line_num, line in enumerate(lines, 1):
                                        if query in line:
                                            results.append({
                                                "file": file_path,
                                                "line_number": line_num,
                                                "content": line.rstrip()
                                            })
                                            # Limit matches per file to avoid too many results
                                            if len(results) >= 20:
                                                break
                                    if len(results) >= 20:
                                        break
                            except Exception:
                                continue  # Skip files we can't read

                            if len(results) >= 20:
                                break
                    else:
                        logger.debug(f"No {ext} files found in {search_path} or find command timed out")

                except subprocess.TimeoutExpired:
                    logger.warning(f"Find command for {ext} files timed out after 2 seconds")
                    continue
                except Exception as e:
                    logger.warning(f"Search for {ext} files failed: {e}")
                    continue

                # Stop if we already have enough results
                if len(results) >= 20:
                    break

            duration = time.time() - start_time
            return {
                "query": query,
                "file_extensions": extensions,
                "results": results[:20],  # Limit results to prevent huge responses
                "found_count": len(results),
                "duration_seconds": round(duration, 2)
            }
        except Exception as e:
            return {"error": str(e)}

    def _create_task(self, task_name: str, task_description: str, **kwargs) -> Dict[str, Any]:
        """Create a task in the project"""
        start_time = time.time()
        try:
            # Create a task file in the project
            tasks_dir = self.project_root / "tasks"
            tasks_dir.mkdir(exist_ok=True)

            task_file = tasks_dir / f"{task_name.replace(' ', '_')}.json"

            task_data = {
                "name": task_name,
                "description": task_description,
                "created_at": self._get_timestamp(),
                "status": "pending",
                "agent": self.config.name
            }

            with open(task_file, 'w') as f:
                json.dump(task_data, f, indent=2)

            duration = time.time() - start_time
            return {
                "task_created": True,
                "task_file": str(task_file),
                "task_data": task_data,
                "duration_seconds": round(duration, 2)
            }
        except Exception as e:
            return {"error": str(e)}

    def _get_project_info(self, **kwargs) -> Dict[str, Any]:
        """Get information about the current project"""
        start_time = time.time()
        try:
            info = {
                "project_root": str(self.project_root),
                "agent_name": self.config.name,
                "capabilities": self.config.capabilities,
                "timestamp": self._get_timestamp(),
                "duration_seconds": 0
            }

            # Check for different project types
            go_project = (self.project_root / "go.mod").exists()
            node_project = (self.project_root / "package.json").exists()
            qwen_config = (self.project_root / ".qwen").exists()

            info.update({
                "has_go_project": go_project,
                "has_node_project": node_project,
                "has_qwen_config": qwen_config,
                "active_duration_seconds": round(time.time() - self._start_time, 2)
            })

            info["duration_seconds"] = round(time.time() - start_time, 2)
            return info
        except Exception as e:
            return {"error": str(e)}

    def _get_timestamp(self) -> str:
        """Get current timestamp as string"""
        from datetime import datetime
        return datetime.now().isoformat()

    def execute_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Execute a specific tool with given parameters"""
        if tool_name not in self.tools:
            return {"error": f"Tool '{tool_name}' not found. Available tools: {list(self.tools.keys())}"}

        try:
            # Add performance logging
            logger.debug(f"Executing tool: {tool_name} with args: {kwargs}")
            start_time = time.time()

            result = self.tools[tool_name](**kwargs)

            duration = time.time() - start_time
            logger.debug(f"Tool {tool_name} completed in {duration:.2f}s")

            return result
        except Exception as e:
            return {"error": f"Tool execution failed: {str(e)}"}

    def run_interactive(self):
        """Run the agent in interactive mode"""
        print(f"Qwen Special Agent v1.0 - {self.config.description}")
        print(f"Project Root: {self.project_root}")
        print(f"Available tools: {', '.join(self.tools.keys())}")
        print("\nType 'help' for commands, 'exit' to quit\n")

        while True:
            try:
                command = input("qwen-agent> ").strip()
                if command.lower() in ['exit', 'quit', 'q']:
                    break
                elif command.lower() == 'help':
                    print(f"\nAvailable tools: {', '.join(self.tools.keys())}")
                    print("Usage: tool_name arg1=value1 arg2=value2")
                    print("Example: analyze_code path=./src")
                    print("Example: search_codebase query='func main' file_extensions='.go,.ts'\n")
                elif command.lower() == 'status':
                    # Provide system status
                    uptime = time.time() - self._start_time
                    print(f"Agent uptime: {uptime:.2f} seconds")
                    print(f"Project root: {self.project_root}")
                    print(f"Tools available: {len(self.tools)}")
                else:
                    # Parse command as tool_name with keyword arguments
                    parts = command.split()
                    if parts:
                        tool_name = parts[0]
                        # Simple parsing of key=value pairs
                        kwargs = {}
                        for part in parts[1:]:
                            if '=' in part:
                                key, value = part.split('=', 1)
                                kwargs[key] = value
                            else:
                                # If no equals, treat as a flag
                                kwargs[part] = True

                        result = self.execute_tool(tool_name, **kwargs)
                        print(f"\nResult: {json.dumps(result, indent=2)}\n")
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")