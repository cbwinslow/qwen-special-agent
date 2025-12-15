"""
Tests for Qwen Special Agent
"""

import unittest
import tempfile
import json
from pathlib import Path
from qwen_special_agent.core import QwenSpecialAgent, AgentConfig


class TestQwenSpecialAgent(unittest.TestCase):
    """Test cases for the Qwen Special Agent"""

    def setUp(self):
        """Set up test fixtures"""
        self.config = AgentConfig(
            name="test-agent",
            description="Test agent for unit tests",
            capabilities=["code_analysis", "project_info"]
        )
        self.agent = QwenSpecialAgent(self.config)

    def test_agent_initialization(self):
        """Test that agent initializes correctly"""
        self.assertEqual(self.agent.config.name, "test-agent")
        self.assertEqual(self.agent.config.description, "Test agent for unit tests")
        self.assertIn("code_analysis", self.agent.config.capabilities)
        self.assertIsNotNone(self.agent.tools)

    def test_get_project_info(self):
        """Test get_project_info tool"""
        result = self.agent.execute_tool("get_project_info")

        self.assertIn("project_root", result)
        self.assertIn("agent_name", result)
        self.assertIn("capabilities", result)
        self.assertIn("timestamp", result)

        self.assertEqual(result["agent_name"], "test-agent")
        self.assertIn("code_analysis", result["capabilities"])

    def test_analyze_code_with_nonexistent_path(self):
        """Test analyze_code tool with nonexistent path"""
        result = self.agent.execute_tool("analyze_code", path="/nonexistent/path")

        self.assertIn("error", result)
        self.assertIn("does not exist", result["error"])

    def test_create_task(self):
        """Test create_task tool"""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Change to temp directory to create task
            original_cwd = Path.cwd()
            import os
            os.chdir(temp_dir)

            try:
                # Create a new agent in the temp directory
                temp_agent = QwenSpecialAgent(self.config)
                result = temp_agent.execute_tool(
                    "create_task",
                    task_name="test_task",
                    task_description="Test task description"
                )

                self.assertEqual(result["task_created"], True)
                self.assertIn("task_file", result)
                self.assertIn("task_data", result)

                # Check that the task file was created
                task_file = Path(result["task_file"])
                self.assertTrue(task_file.exists())

                # Check content of the task file
                with open(task_file, 'r') as f:
                    task_data = json.load(f)

                self.assertEqual(task_data["name"], "test_task")
                self.assertEqual(task_data["description"], "Test task description")
                self.assertEqual(task_data["status"], "pending")
                self.assertEqual(task_data["agent"], "test-agent")
            finally:
                os.chdir(original_cwd)

    def test_available_tools(self):
        """Test that all expected tools are available"""
        expected_tools = [
            "analyze_code",
            "setup_project",
            "generate_docs",
            "run_tests",
            "build_project",
            "search_codebase",
            "create_task",
            "get_project_info"
        ]

        for tool in expected_tools:
            self.assertIn(tool, self.agent.tools)

    def test_invalid_tool(self):
        """Test execution of invalid tool"""
        result = self.agent.execute_tool("invalid_tool")

        self.assertIn("error", result)
        self.assertIn("not found", result["error"])
        self.assertIn("Available tools", result["error"])


if __name__ == "__main__":
    unittest.main()