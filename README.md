# Print Folder Structure

A simple Python tool to visualize directory structures in a beautiful tree format. Perfect for documenting project layouts or exploring codebases.

## Features

- 🌳 **Beautiful Unicode tree visualization** with automatic fallback to ASCII
- 📋 **Copy output to clipboard** for easy sharing
- 💾 **Save output to text files** for documentation
- 🔍 **Control depth of traversal** to focus on specific levels
- 👁️ **Show/hide hidden files** and directories
- 🖥️ **Smart terminal detection** - Unicode on modern terminals, ASCII on legacy systems
- 🚀 **Multiple CLI launchers** - use `pfs`, `tree`, or `print-folder-structure`
- 🔒 **Graceful error handling** for permission issues
- 🌍 **Cross-platform compatibility** (Windows, macOS, Linux)

## Installation

### Quick Setup (Windows)

For Windows users, we provide convenient batch files:

```cmd
# Clone the repository
git clone <repository-url>
cd print_folder_structure

# Run the setup script (installs uv if needed and sets up everything)
setup.bat
```

### Manual Setup (All Platforms)

This project uses [uv](https://docs.astral.sh/uv/) for dependency management. First, make sure you have uv installed:

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then install the project:

```bash
# Clone the repository
git clone <repository-url>
cd print_folder_structure

# Create virtual environment and install
uv venv
uv pip install -e .
```

## Usage

### Quick Start

The tool provides multiple convenient launchers:

**Windows (using batch files):**
```cmd
# Short and sweet (recommended)
pfs.bat .

# Interactive with help
tree.bat .

# Without arguments shows interactive menu
tree.bat
```

**All platforms (after installation):**
```bash
# Short and sweet (recommended)  
pfs .

# Alternative short form
tree .

# Full name
print-folder-structure .
```

### Basic Usage

**Windows:**
```cmd
# Print structure of current directory
pfs.bat .

# Print structure of specific directory  
pfs.bat C:\path\to\directory

# Limit depth (great for large projects)
pfs.bat . -d 3

# Interactive mode with prompts
tree.bat
```

**Unix/Linux/macOS:**
```bash
# Print structure of current directory
pfs .

# Print structure of specific directory
pfs /path/to/directory  

# Limit depth (great for large projects)
pfs . -d 3
```

### Advanced Options

```bash
# Copy to clipboard for easy sharing
pfs . --clipboard

# Save to file for documentation
pfs . --output project_structure.txt

# Show hidden files and directories
pfs . --show-hidden

# Force ASCII mode (for compatibility)
pfs . --ascii

# Combine multiple options
pfs . --max-depth 2 --clipboard --output structure.txt --show-hidden
```

### Command Line Options

- `path`: The directory to analyze (required)
- `--clipboard`, `-c`: Copy output to clipboard
- `--output`, `-o`: Save output to a file  
- `--max-depth`, `-d`: Maximum depth to traverse (default: unlimited)
- `--show-hidden`, `-a`: Show hidden files and directories (files starting with `.`)
- `--ascii`: Force ASCII characters instead of Unicode (for compatibility)

## Example Output

**Unicode mode** (default on modern terminals):
```
my_project/
├── src/
│   ├── __init__.py
│   ├── main.py
│   └── utils/
│       ├── __init__.py
│       └── helpers.py
├── tests/
│   ├── test_main.py
│   └── test_utils.py
├── pyproject.toml
└── README.md
```

**ASCII mode** (fallback for compatibility):
```
my_project/
|-- src/
|   |-- __init__.py
|   |-- main.py
|   +-- utils/
|       |-- __init__.py
|       +-- helpers.py
|-- tests/
|   |-- test_main.py
|   +-- test_utils.py
|-- pyproject.toml
+-- README.md
```

## Terminal Compatibility

The tool automatically detects your terminal's Unicode support:

- **Modern terminals** (Linux/macOS terminal, Windows Terminal, PowerShell Core, VS Code terminal): Beautiful Unicode characters by default
- **Legacy terminals** (Windows Command Prompt): Automatic fallback to ASCII characters  
- **Force ASCII mode**: Use `--ascii` flag for maximum compatibility

### Terminal Detection

The tool uses smart detection to determine Unicode support:
- ✅ **Auto-detected Unicode**: Windows Terminal, PowerShell Core, most Linux/macOS terminals
- ✅ **Auto-detected ASCII**: Windows Command Prompt, older terminals
- ⚙️ **Manual override**: Use `--ascii` to force ASCII mode anywhere

## Development

### Running Tests

```bash
# Install development dependencies
uv pip install -e ".[dev]"

# Run tests
pytest
```

### Code Formatting

```bash
# Format code
black src/ tests/

# Lint code
ruff check src/ tests/
```

## Dependencies

- Python 3.8+
- `pyperclip` for clipboard functionality

## License

This project is open source and available under the MIT License.