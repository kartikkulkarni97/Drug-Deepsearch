# Setup Guide - Using uv with Python 3.13

This project uses **uv** (a fast Python package manager) and requires **Python 3.13**.

## Quick Start

### 1. Install uv

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Or with pip:**
```bash
pip install uv
```

### 2. Install Python 3.13 (if not already installed)

uv can automatically install Python versions:

```bash
uv python install 3.13
```

Or use your system's package manager:
- **macOS**: `brew install python@3.13`
- **Ubuntu/Debian**: `sudo apt install python3.13`
- **Windows**: Download from [python.org](https://www.python.org/downloads/)

### 3. Set up the project

```bash
# Navigate to project directory
cd pod_neuro_deep_search

# Create virtual environment and install dependencies
uv sync

# Activate the virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 4. Verify installation

```bash
python --version  # Should show Python 3.13.x
uv --version      # Should show uv version
```

## Common uv Commands

### Install dependencies
```bash
uv sync                    # Install all dependencies from pyproject.toml
uv pip install <package>    # Install a new package
```

### Update dependencies
```bash
uv sync --upgrade          # Update all dependencies
uv pip install --upgrade <package>  # Update specific package
```

### Run commands
```bash
uv run python main.py      # Run with uv's environment
uv run uvicorn main:app --reload  # Run server
```

### Add new dependencies
```bash
# Add to pyproject.toml manually, then:
uv sync

# Or use uv to add (updates pyproject.toml):
uv add <package-name>
```

## Migration from pip/venv

If you were previously using `pip` and `venv`:

1. **Remove old virtual environment:**
   ```bash
   rm -rf venv/  # or rmdir /s venv on Windows
   ```

2. **Use uv instead:**
   ```bash
   uv sync  # Creates .venv/ and installs everything
   ```

3. **Activate new environment:**
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Troubleshooting

### Python 3.13 not found
```bash
# Let uv install it automatically
uv python install 3.13

# Or specify path explicitly
uv sync --python 3.13
```

### Package installation issues
```bash
# Clear uv cache
uv cache clean

# Reinstall everything
rm -rf .venv
uv sync
```

### Lock file issues
```bash
# Regenerate lock file
uv lock
uv sync
```

## Project Structure

- `pyproject.toml` - Project configuration and dependencies (replaces requirements.txt)
- `.python-version` - Specifies Python 3.13
- `.venv/` - Virtual environment (created by uv)

## Notes

- **uv** is much faster than pip (10-100x faster)
- Dependencies are managed in `pyproject.toml` instead of `requirements.txt`
- The virtual environment is created in `.venv/` by default (not `venv/`)
- Python 3.13 is required and specified in `pyproject.toml`
