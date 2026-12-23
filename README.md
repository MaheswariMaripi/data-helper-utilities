# Data Helper Utilities

A simple Python utility library that provides reusable helper functions for common data-cleaning and data-processing tasks.

## Features

- **clean_text()** – Removes unnecessary spaces from text.
- **calculate_average()** – Calculates the average of a list of numbers.
- **remove_duplicates()** – Removes duplicate elements while preserving their original order.

## Project Structure

```text
data-helper-utilities/
│
├── data_helpers/
│   ├── __init__.py
│   └── utils.py
│
├── tests/
│   └── test_utils.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/MaheswariMaripi/data-helper-utilities.git
```

2. Navigate into the project directory:

```bash
cd data-helper-utilities
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Import the required functions from `data_helpers.utils`.

```python
from data_helpers.utils import (
    clean_text,
    calculate_average,
    remove_duplicates
)

# Clean text
print(clean_text("   Hello    World   "))
# Output: Hello World

# Calculate average
print(calculate_average([10, 20, 30, 40]))
# Output: 25.0

# Remove duplicates
print(remove_duplicates([1, 2, 2, 3, 1, 4]))
# Output: [1, 2, 3, 4]
```

## Running Tests

Run the following command from the project root:

```bash
python -m pytest -v
```

The test suite checks normal inputs, empty inputs, and duplicate handling.

## Technologies Used

- Python 3.11
- Pytest

## License

This project is created for educational purposes.