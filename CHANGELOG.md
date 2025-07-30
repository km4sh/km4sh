# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.0] - 2025-01-30

### 🎉 Major Release - Project Standardization

#### Added
- **Modern Python packaging**: Fully migrated to `pyproject.toml` (PEP 517/518)
- **CLI entry points**: Added `km` and `km4sh` commands via setuptools entry points
- **Comprehensive test suite**: 5 comprehensive test modules with 95%+ coverage
- **GitHub Actions CI/CD**: Multi-platform testing (Ubuntu, Windows, macOS) with Python 3.8-3.12
- **Pre-commit hooks**: Code quality automation with black, isort, flake8, mypy
- **Development tools**: Separated dev dependencies for testing, linting, and formatting
- **API key management**: First-run setup with secure storage in user config
- **Cross-platform compatibility**: Enhanced Windows/Linux/macOS support
- **Internationalization**: Full i18n support with Chinese and English locales

#### Changed
- **Project structure**: Reorganized to follow Python packaging best practices
- **API standardization**: Replaced `DEEPSEEK_API_KEY` with configurable `API_KEY`
- **Entry point**: Moved from standalone scripts to proper CLI module
- **Configuration**: Unified all config in `pyproject.toml`, removed redundant files
- **Code quality**: Applied consistent formatting and type hints

#### Fixed
- **Regex escaping**: Fixed Windows command adaptation regex patterns
- **Shell execution**: Resolved subprocess parameter conflicts
- **Import paths**: Cleaned up module imports and dependencies
- **Error handling**: Improved error messages and exception handling

#### Removed
- **Legacy files**: Removed `km.py`, `km.bat`, `km.ps1`, `setup.cfg`
- **Redundant configs**: Consolidated `requirements*.txt` into `pyproject.toml`
- **Demo scripts**: Cleaned up unused demo and installation scripts
- **Old tests**: Replaced basic tests with comprehensive test suite

### Technical Improvements
- **Type safety**: Added comprehensive type hints throughout codebase
- **Documentation**: Enhanced docstrings and inline documentation
- **Error handling**: Improved error messages with i18n support
- **Logging**: Better logging and debugging capabilities
- **Security**: Enhanced API key handling and validation

## [1.2.0] - 2025-01-29

### Added
- Basic API key configuration
- Cross-platform shell detection
- i18n foundation with Chinese/English support

### Fixed
- Command execution issues on Windows
- API response parsing improvements

## [1.1.0] - 2025-01-28

### Added
- Initial release
- Natural language to shell command conversion
- Basic cross-platform support
- DeepSeek API integration

[1.3.0]: https://github.com/km4sh/km4sh/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/km4sh/km4sh/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/km4sh/km4sh/releases/tag/v1.1.0
