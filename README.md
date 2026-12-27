# 🎄 Christmas Tree Generator

A fun, lightweight Python script that uses the built-in `turtle` graphics library to draw a colorful, star-shaped Christmas tree. 

![Python](https://img.shields.io/badge/Python-3.12-blue)

## ✨ Features
- Draws a perfectly symmetrical triangle of stars.
- Randomized colors from a customizable palette.
- Fully documented and modular code.
- Zero external dependencies (uses Python's standard library).

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- [UV](https://docs.astral.sh/uv/) (for environment management)

### Installation & Running
1. Clone or download this repository.
2. Open your terminal in the project directory.
3. Run the script using UV:

```bash
uv run main.py
```

*Note: A window will pop up and draw the tree. Close the window to exit the program.*

## 🎨 Customization

You can easily change the look of the tree by editing the `CONFIGURATION` section at the top of `main.py`.

### Change the Color Palette
Find the `TREE_COLORS` list and change the colors to your preference:

```python
TREE_COLORS = ["red", "green", "gold"]
```

### Make the Tree Bigger
Adjust the size and spacing variables:

```python
TREE_ROWS = 12       # Makes the tree taller
STAR_SIZE = 25       # Makes the stars larger
STAR_SPACING = 45    # Spreads the tree wider
```

## 📁 Project Structure

```text
christmas-tree/
├── .gitignore          # Ignores virtual environments and cache files
├── .python-version     # Pins the Python version for UV
├── main.py             # The main executable script
├── pyproject.toml      # Project metadata and dependencies (none required)
├── README.md           # This file
└── uv.lock             # Locks the exact environment versions
```

## 🛠️ Troubleshooting

- **Window flashes and closes immediately:** Ensure you are running the script via `uv run main.py` and not just `python main.py`, as `uv` handles the environment setup correctly.
- **`ModuleNotFoundError: _tkinter`:** On Linux, you may need to install `python3-tk` via your package manager (e.g., `sudo apt install python3-tk`).