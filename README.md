# AdNabu QA Automation Assignment

A Selenium-based test automation framework for AdNabu application using the Page Object Model (POM) design pattern.

## 🚀 Quick Start

Follow these steps to get your automated tests running in under 5 minutes:

### Prerequisites
- Python 3.7 or higher
- pip package manager
- Chrome browser (latest version recommended)

### Step 1: Clone and Setup
```bash
# Clone the repository
git clone https://github.com/yekinikazeem/Yekini_AdNabu-QA-Assignment.git
cd Yekini_AdNabu-QA-Assignment

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Tests
```bash
# Run all tests
pytest

# Run with detailed output
pytest -v

# Run specific test file
pytest tests/test_search_add_to_cart.py -v
```

## 📋 Detailed Setup Instructions

### 1. Environment Setup
```bash
# Create isolated Python environment
python3 -m venv venv

# Activate the environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### 2. Install Required Packages
```bash
pip install selenium
pip install pytest
pip install python-dotenv
```

### 3. WebDriver Setup
The project automatically manages ChromeDriver, but ensure:
- Chrome browser is installed
- Chrome is updated to the latest version
- Internet connection available for WebDriver downloads

## 🧪 Running Tests

### Basic Test Execution
```bash
# Run all tests in the project
pytest

# Run tests with verbose output (shows test names and results)
pytest -v

# Run tests and stop on first failure
pytest -x

# Run tests with maximum verbosity
pytest -vv
```

### Specific Test Execution
```bash
# Run only search and add-to-cart tests
pytest tests/test_search_add_to_cart.py

# Run with detailed output
pytest tests/test_search_add_to_cart.py -v

# Run a specific test function
pytest tests/test_search_add_to_cart.py::test_search_product -v
```

### Test Reporting
```bash
# Generate HTML test report
pytest --html=report.html

# Generate XML report for CI/CD
pytest --junitxml=report.xml

# Show test durations
pytest --durations=10
```

## 📁 Project Structure

```
AdNabu-QA-Assignment/
├── pages/                    # Page Object Model classes
│   ├── __init__.py
│   └── home_page.py         # Home page interactions
├── tests/                    # Test cases
│   └── test_search_add_to_cart.py   # Search and cart tests
├── utils/                    # Helper utilities
│   ├── __init__.py
│   └── driver_setup.py      # WebDriver configuration
├── pytest.ini               # Pytest configuration
├── requirements.txt         # Python dependencies
└── README.md               # This documentation
```

## 🔧 Configuration

### Pytest Configuration (pytest.ini)
```ini
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

## 🐛 Troubleshooting

Troubleshooting

1. Ensure Chrome browser is installed
2. Ensure dependencies are installed:
   pip install -r requirements.txt
3. Ensure virtual environment is activated

Modifying Page Objects
- Update locators in `pages/home_page.py`
- Add new methods for page interactions
- Maintain separation of concerns

Test Result

============================= test session starts =============================

tests/test_search_add_to_cart.py::test_search_and_add_to_cart PASSED

============================== 1 passed ==============================

Best Practices

- ✅ Use explicit waits over sleep()
- ✅ Follow Page Object Model pattern
- ✅ Write descriptive test names
- ✅ Keep tests independent
- ✅ Use fixtures for setup/teardown
- ✅ Parameterize tests when possible

---

**Author:** Yekini Kazeem
**Last Updated:** May 2026
