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

km4sh supports multiple AI providers:

### DeepSeek API (Default)
On first run, km4sh will prompt you to enter your DeepSeek API key:
- Get your API key at: https://platform.deepseek.com
- Set environment variable: `export API_KEY="your-deepseek-api-key"`

### Volcengine API (火山引擎)
To use Volcengine API, set the ARK_API_KEY environment variable:
- Get your API key from Volcengine console
- Set environment variable: `export ARK_API_KEY="your-volcengine-api-key"`

km4sh will automatically detect which provider to use based on available API keys.

Alternatively, API keys will be saved securely on first run for future use.

## Development Setup

1. Clone the repository
2. Install in development mode: `pip install -e .[dev]`
3. Run tests: `pytest`
4. Format code: `black src tests`
5. Check types: `mypy src`
