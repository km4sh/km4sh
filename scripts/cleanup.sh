#!/bin/bash
"""
Code cleanup and formatting script for km project
"""

set -e

echo "🧹 Starting code cleanup..."

# Check if we're in the right directory
if [[ ! -f "km.py" ]]; then
    echo "❌ Please run this script from the km project root directory"
    exit 1
fi

echo "📋 Installing development dependencies..."
pip install -q black isort flake8 mypy 2>/dev/null || echo "⚠️  Some dev dependencies might not be available"

echo "🎨 Formatting Python code with black..."
if command -v black &> /dev/null; then
    black . --line-length 127 --quiet
    echo "✅ Code formatted with black"
else
    echo "⚠️  black not available, skipping formatting"
fi

echo "📦 Sorting imports with isort..."
if command -v isort &> /dev/null; then
    isort . --profile black --quiet
    echo "✅ Imports sorted with isort"
else
    echo "⚠️  isort not available, skipping import sorting"
fi

echo "🔍 Linting with flake8..."
if command -v flake8 &> /dev/null; then
    flake8 . --statistics || echo "⚠️  Some linting issues found"
    echo "✅ Linting completed"
else
    echo "⚠️  flake8 not available, skipping linting"
fi

echo "📝 Checking type hints with mypy..."
if command -v mypy &> /dev/null; then
    mypy src/km/ --ignore-missing-imports --no-strict-optional || echo "⚠️  Some type issues found"
    echo "✅ Type checking completed"
else
    echo "⚠️  mypy not available, skipping type checking"
fi

echo "🧪 Running quick tests..."
if command -v python &> /dev/null; then
    python -m py_compile km.py
    python -c "import sys; sys.path.insert(0, 'src'); import km" 2>/dev/null && echo "✅ Import test passed" || echo "⚠️  Import test failed"
else
    echo "⚠️  Python not available for testing"
fi

echo "📊 Generating project statistics..."
echo "Project file counts:"
find . -name "*.py" -not -path "./.git/*" -not -path "./__pycache__/*" | wc -l | xargs echo "  Python files:"
find . -name "*.sh" -not -path "./.git/*" | wc -l | xargs echo "  Shell scripts:"
find . -name "*.md" -not -path "./.git/*" | wc -l | xargs echo "  Documentation files:"

echo "Code line counts:"
find . -name "*.py" -not -path "./.git/*" -not -path "./__pycache__/*" -exec wc -l {} + | tail -n 1 | xargs echo "  Total Python lines:"

echo "✅ Code cleanup completed!"
echo ""
echo "🚀 Next steps:"
echo "  - Review any linting warnings above"
echo "  - Run 'python tests/functional_test.py' for functional testing"
echo "  - Commit your changes if everything looks good"
