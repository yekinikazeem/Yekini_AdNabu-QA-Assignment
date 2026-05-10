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

### Environment Variables
Create a `.env` file for sensitive data:
```
BASE_URL=https://your-test-site.com
USERNAME=test_user
PASSWORD=test_pass
```

## 🐛 Troubleshooting

### Common Issues

**1. WebDriver Issues:**
```bash
# Check Chrome version
google-chrome --version

# Manual WebDriver download (if auto-download fails)
# Download from: https://chromedriver.chromium.org/downloads
```

**2. Import Errors:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

**3. Test Failures:**
```bash
# Run with detailed error output
pytest -v -s

# Run single failing test
pytest tests/test_file.py::test_function -v -s
```

**4. Browser Issues:**
- Ensure Chrome browser is installed and updated
- Check internet connection for test site access
- Verify no firewall blocking browser automation

### Debug Mode
```bash
# Run tests with browser visible (no headless mode)
# Modify driver_setup.py to set headless=False

# Add pauses between actions
# Use time.sleep(2) in test steps for debugging
```

## 📊 Test Results

After running tests, you'll see output like:
```
============================= test session starts ==============================
platform darwin -- Python 3.9.7, pytest-7.1.2, pluggy-1.0.0
rootdir: /path/to/project
collected 3 items

tests/test_search_add_to_cart.py::TestSearchAddToCart::test_search_product PASSED
tests/test_search_add_to_cart.py::TestSearchAddToCart::test_add_to_cart PASSED
tests/test_search_add_to_cart.py::TestSearchAddToCart::test_cart_verification PASSED

============================== 3 passed in 15.67s =============================
```

## 🛠️ Development

### Adding New Tests
1. Create test file in `tests/` directory
2. Follow naming convention: `test_*.py`
3. Use Page Object Model from `pages/` directory
4. Import utilities from `utils/` directory

### Modifying Page Objects
- Update locators in `pages/home_page.py`
- Add new methods for page interactions
- Maintain separation of concerns

## 📈 Best Practices

- ✅ Use explicit waits over sleep()
- ✅ Follow Page Object Model pattern
- ✅ Write descriptive test names
- ✅ Keep tests independent
- ✅ Use fixtures for setup/teardown
- ✅ Parameterize tests when possible

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/new-test`
3. Make changes and test thoroughly
4. Commit changes: `git commit -m "Add new test case"`
5. Push to branch: `git push origin feature/new-test`
6. Create Pull Request

## 📞 Support

For issues or questions:
1. Check this README first
2. Review test output for error messages
3. Check browser and WebDriver compatibility
4. Verify all prerequisites are met

## 📝 Notes

- Tests are designed to run on the AdNabu platform
- Ensure test environment is accessible before running
- Some tests may require valid user credentials
- Browser automation may be affected by anti-bot measures

---

**Author:** Yekini Kazeem
**Last Updated:** May 2026