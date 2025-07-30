# Installation Guide

## Quick Install

```bash
# Install from source (development)
pip install -e .

# Install with development dependencies
pip install -e .[dev]
```

## System Requirements

- Python 3.8+
- pip package manager

## Usage

After installation, use either command:

```bash
km "your natural language command"
# or
km4sh "your natural language command"
```

## API Key Setup

On first run, km4sh will prompt you to enter your API key, which will be saved securely for future use.

Alternatively, set environment variable:
```bash
export API_KEY="your-api-key"
```

## Development Setup

1. Clone the repository
2. Install in development mode: `pip install -e .[dev]`
3. Run tests: `pytest`
4. Format code: `black src tests`
5. Check types: `mypy src`
