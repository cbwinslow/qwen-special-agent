#!/bin/bash

# Script to publish Qwen Special Agent to GitHub/GitLab

set -e  # Exit on any error

echo "==========================================="
echo "Qwen Special Agent Publisher"
echo "==========================================="

# Function to display help
show_help() {
    echo "Usage: $0 [github|gitlab] [options]"
    echo ""
    echo "Options:"
    echo "  --remote-name REMOTE    Git remote name (default: origin)"
    echo "  --branch BRANCH       Git branch (default: main)"
    echo "  --token TOKEN         Git token for authentication"
    echo "  -h, --help            Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 github --token abc123"
    echo "  $0 gitlab --remote-name upstream --branch develop"
}

# Default values
REMOTE_NAME="origin"
BRANCH="main"
GIT_TOKEN=""
PLATFORM=""

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        github|gitlab)
            PLATFORM="$1"
            shift
            ;;
        --remote-name)
            REMOTE_NAME="$2"
            shift 2
            ;;
        --branch)
            BRANCH="$2"
            shift 2
            ;;
        --token)
            GIT_TOKEN="$2"
            shift 2
            ;;
        -h|--help)
            show_help
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            show_help
            exit 1
            ;;
    esac
done

if [ -z "$PLATFORM" ]; then
    echo "Error: Please specify platform (github or gitlab)"
    show_help
    exit 1
fi

echo "Platform: $PLATFORM"
echo "Remote: $REMOTE_NAME"
echo "Branch: $BRANCH"
echo "Remote name: $REMOTE_NAME"

# Validate current directory has the project
if [ ! -f "setup.py" ] || [ ! -f "qwen_special_agent/__init__.py" ]; then
    echo "Error: Not in Qwen Special Agent project root directory"
    exit 1
fi

echo "✓ Confirmed in Qwen Special Agent project directory"

# Check if git repository exists
if [ ! -d ".git" ]; then
    echo "Initializing new Git repository..."
    git init
    git add .
    git commit -m "Initial commit: Qwen Special Agent"
fi

echo "✓ Git repository exists"

# Configure git if token is provided
if [ ! -z "$GIT_TOKEN" ]; then
    REPO_URL=$(git remote get-url $REMOTE_NAME 2>/dev/null || echo "")
    if [ -z "$REPO_URL" ]; then
        echo "No remote repository configured. Please add one first:"
        echo "git remote add origin <repository-url>"
        exit 1
    fi
    
    # Replace https:// with token for authentication
    if [[ $REPO_URL == https://* ]]; then
        SECURE_REPO_URL=$(echo $REPO_URL | sed "s/https:\/\//https:\/\/$GIT_TOKEN@/")
        git remote set-url $REMOTE_NAME $SECURE_REPO_URL
        echo "✓ Configured Git with token authentication"
    fi
fi

# Add and commit changes
echo "Staging all files..."
git add .

# Check if there are changes to commit
if ! git diff --staged --quiet; then
    echo "Committing changes..."
    git commit -m "Publish: Qwen Special Agent v1.0.0"
else
    echo "No changes to commit"
fi

# Tag the release
VERSION=$(python3 setup.py --version 2>/dev/null || echo "1.0.0")
git tag -a "v$VERSION" -m "Release version $VERSION"
echo "✓ Created tag v$VERSION"

# Push to remote
echo "Pushing to $REMOTE_NAME..."
git push $REMOTE_NAME $BRANCH
git push $REMOTE_NAME --tags

echo "✓ Successfully published to $PLATFORM repository"

echo ""
echo "Repository has been published to your $PLATFORM repository!"
echo "You can find it at your $PLATFORM repository page."