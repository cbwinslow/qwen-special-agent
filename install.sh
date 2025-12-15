#!/bin/bash

# Qwen Special Agent Installer Script

set -e  # Exit on any error

echo "==========================================="
echo "Qwen Special Agent Installer"
echo "==========================================="

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not found."
    exit 1
fi

echo "✓ Python 3 is available"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is required but not found."
    exit 1
fi

echo "✓ pip3 is available"

# Check current directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "Installing from: $SCRIPT_DIR"

# Check if setup.py exists in the current directory
if [ ! -f "$SCRIPT_DIR/setup.py" ]; then
    echo "Error: setup.py not found. Please run this script from the project root."
    exit 1
fi

echo "✓ Found setup.py"

# Install the package
echo "Installing Qwen Special Agent..."
pip3 install -e .

if [ $? -eq 0 ]; then
    echo "✓ Qwen Special Agent installed successfully!"
    echo ""
    echo "You can now use the agent with:"
    echo "  qwen-agent --help"
    echo "  qwen-agent --interactive"
    echo "  python3 -m qwen_special_agent.cli --help"
    echo ""
    echo "For more information, visit: https://github.com/qwen/qwen-special-agent"
else
    echo "✗ Installation failed. Please check the error messages above."
    exit 1
fi