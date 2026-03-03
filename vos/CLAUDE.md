# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Vos is a structured Python project with organized source code, tests, documentation, and a dedicated virtual environment. The project appears to follow standard Python project conventions with separation of concerns into core functionality, LLM integration, and user interface components.

## Repository Structure

```
vos/
├── src/              # Source code
│   ├── core/        # Core business logic
│   ├── llm/         # LLM/AI integration
│   ├── ui/          # User interface components
│   └── main.py      # Main application entry point
├── tests/           # Test suite
│   ├── core/        # Core module tests
│   ├── llm/         # LLM module tests
│   └── ui/          # UI module tests
├── docs/            # Documentation
│   ├── api/         # API documentation
│   ├── deployment/  # Deployment guides
│   └── development/ # Development guides
└── vos/             # Python virtual environment
    ├── Scripts/     # Activation scripts (Windows)
    ├── Lib/         # Python packages
    └── Include/     # Headers
```

## Development Commands

### Environment Setup

```bash
# Activate virtual environment
# Windows:
vos\Scripts\activate

# Unix/MacOS:
source vos/bin/activate

# Install dependencies (if requirements.txt exists)
pip install -r requirements.txt
```

### Running the Application

```bash
# Activate environment first
vos\Scripts\activate

# Run main application
python src/main.py

# Or if installed as package
python -m vos
```

### Running Tests

```bash
# Activate environment
vos\Scripts\activate

# Run all tests
pytest tests/

# Run specific test module
pytest tests/core/

# Run with coverage
pytest --cov=src tests/

# Run single test file
pytest tests/core/test_specific.py
```

### Development Tools

```bash
# Linting
pylint src/
flake8 src/

# Type checking
mypy src/

# Formatting
black src/
isort src/
```

## Code Architecture

### Source Code (src/)

**Core Module (core/)**
- Business logic and domain models
- Data processing and algorithms
- Core functionality independent of UI or LLM
- Utility functions and helpers

**LLM Module (llm/)**
- Language model integration
- API clients for LLM services (OpenAI, Anthropic, etc.)
- Prompt engineering and management
- Response parsing and processing
- Token counting and cost tracking

**UI Module (ui/)**
- User interface components
- CLI (Command Line Interface) or GUI elements
- Input/output handling
- Display formatting
- User interaction logic

**Main Entry Point (main.py)**
- Application initialization
- Orchestrates core, LLM, and UI modules
- Configuration loading
- Error handling
- Logging setup

### Testing (tests/)

Mirrors source structure:
- `tests/core/` - Unit tests for core functionality
- `tests/llm/` - Tests for LLM integration (may use mocks)
- `tests/ui/` - UI component tests

### Documentation (docs/)

**api/** - API documentation
- Module documentation
- Function signatures
- Usage examples

**deployment/** - Deployment guides
- Server setup
- Configuration
- Production considerations

**development/** - Development guides
- Setup instructions
- Contribution guidelines
- Architecture decisions

## Development Notes

### Virtual Environment

The `vos/` directory contains an isolated Python environment:
- Separate from system Python
- Project-specific dependencies
- Reproducible environment

### Project Organization

Follows Python best practices:
- Source code in `src/`
- Tests in `tests/` (mirrors src structure)
- Documentation in `docs/`
- Virtual environment isolated

### Common Dependencies

Likely includes:
- **LLM Libraries:** `openai`, `anthropic`, `langchain`
- **Testing:** `pytest`, `pytest-cov`, `unittest`
- **CLI:** `click`, `argparse`, `rich`
- **Configuration:** `pyyaml`, `python-dotenv`
- **Utilities:** `requests`, `pandas`, `numpy`

## Common Workflows

### Adding New Feature

1. **Implement in src/core/ or appropriate module:**
```python
# src/core/new_feature.py
def new_functionality():
    pass
```

2. **Add tests:**
```python
# tests/core/test_new_feature.py
def test_new_functionality():
    assert new_functionality() == expected
```

3. **Update documentation:**
```markdown
# docs/api/new_feature.md
```

4. **Run tests:**
```bash
pytest tests/
```

### Integrating New LLM Provider

1. **Add provider client in src/llm/:**
```python
# src/llm/new_provider.py
class NewProviderClient:
    def __init__(self, api_key):
        pass

    def generate(self, prompt):
        pass
```

2. **Update main.py to support new provider**

3. **Add tests with mocked responses**

### Building and Distributing

```bash
# Create package
python setup.py sdist bdist_wheel

# Install locally
pip install -e .

# Upload to PyPI (if public)
twine upload dist/*
```

## Configuration

### Environment Variables

Likely uses `.env` file:
```
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
LOG_LEVEL=INFO
ENVIRONMENT=development
```

### Configuration Files

May include:
- `config.yaml` or `config.json` for app settings
- `.env` for secrets
- `pyproject.toml` or `setup.py` for package config

## Testing

### Running Specific Tests

```bash
# Test a specific module
pytest tests/llm/

# Test a specific function
pytest tests/core/test_utils.py::test_specific_function

# Run with verbose output
pytest -v

# Run with print statements shown
pytest -s
```

### Test Coverage

```bash
# Generate coverage report
pytest --cov=src --cov-report=html tests/

# View in browser
open htmlcov/index.html
```

## Documentation

### Generating Docs

If using Sphinx or similar:
```bash
cd docs/
make html
# View at docs/_build/html/index.html
```

### API Documentation

Check `docs/api/` for module-specific documentation.

## Troubleshooting

### Virtual Environment Issues

**Environment not activating:**
- Check activation script exists
- Use correct command for OS

**Missing packages:**
```bash
pip install -r requirements.txt
```

**Corrupted environment:**
```bash
# Delete and recreate
rm -rf vos/
python -m venv vos
vos\Scripts\activate
pip install -r requirements.txt
```

### LLM Integration Issues

**API Key errors:**
- Set environment variables
- Check `.env` file

**Rate limiting:**
- Implement exponential backoff
- Use provider's rate limiting tools

**Token limits:**
- Implement chunking for long texts
- Monitor token usage

## Project Maintenance

### Updating Dependencies

```bash
# Update specific package
pip install --upgrade package_name

# Update all packages
pip list --outdated
pip install --upgrade package1 package2

# Freeze updated dependencies
pip freeze > requirements.txt
```

### Code Quality

```bash
# Run all quality checks
black src/ tests/
isort src/ tests/
pylint src/
mypy src/
pytest --cov=src tests/
```
