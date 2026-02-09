# Python Vibium UI Automation Demo

A Python-based UI automation framework using Vibium for browser automation with async/await patterns and pytest testing.

## Project Overview

This project demonstrates a modern approach to UI automation testing with:
- **Async/Await Pattern**: Leverages Python's asyncio for non-blocking browser operations
- **Page Object Model**: Organized page classes for maintainable test code
- **Environment Configuration**: Support for multiple environments (dev, staging)
- **HTML Reporting**: Automatic HTML test report generation

## Project Structure

```
VibiumDemo/
├── src/
│   ├── config/                 # Environment configuration
│   │   ├── dev_env.py         # Development environment variables
│   │   ├── staging_env.py     # Staging environment variables
│   │   └── env_loader.py      # Environment loader utility
│   ├── pages/                  # Page Object Models
│   │   ├── base_page.py       # Base page class with common methods
│   │   └── login_page.py      # Login page object
│   ├── workflows/              # Test workflows
│   │   └── login_workflow.py  # Login test workflow
│   └── tests/                  # Test files
│       ├── conftest.py        # Pytest configuration and fixtures
│       └── test_login.py      # Login test
├── assets/                     # Test assets (CSS, etc.)
├── pytest.ini                  # Pytest configuration
├── requirements.txt            # Python dependencies
└── report.html                 # Generated HTML test report
```

## Prerequisites

- Python 3.9 or higher
- pip (Python package installer)
- Git (for version control)

## Installation

### 1. Clone the Repository

```bash
git clone git@github.com:officialdeepurajagopal/PythonVibiumUIAutomationDemo.git
cd VibiumDemo
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- **pytest**: Testing framework
- **pytest-asyncio**: Async support for pytest
- **pytest-html**: HTML report generation
- **vibium**: Browser automation library

## Configuration

### Environment Variables

Edit `src/config/dev_env.py` to configure your test environment:

```python
USERNAME = "your_username"
PASSWORD = "your_password"
LOGIN_URL = "https://your-test-url.com"
```

For staging environment, update `src/config/staging_env.py` accordingly.

## Running Tests

### 1. Run All Tests

```bash
pytest
```

### 2. Run Tests with Verbose Output

```bash
pytest -v
```

### 3. Run Specific Test File

```bash
pytest src/tests/test_login.py -v
```

### 4. Run Specific Test Function

```bash
pytest src/tests/test_login.py::test_login -v
```

### 5. Run with Show Output

```bash
pytest -v -s
```

The `-s` flag shows print statements and other output.

## Generating HTML Report

HTML reports are automatically generated when you run tests. The report will be created as `report.html` in the project root directory.

To generate a report and open it:

```bash
# Run tests (this automatically generates report.html)
pytest -v

# Open the report in your default browser
open report.html  # On macOS
# or
start report.html  # On Windows
# or
xdg-open report.html  # On Linux
```

## Test Report Details

The HTML report includes:
- Test execution summary
- Pass/fail status for each test
- Execution time
- Detailed test information
- Environment metadata

## Project Features

### Base Page Class (`src/pages/base_page.py`)

Common methods available to all page objects:
- `navigate(url)` - Navigate to a URL
- `find(selector)` - Find an element by CSS selector
- `click(selector)` - Click an element
- `type(selector, text)` - Type text into an element
- `check_element_visible(selector)` - Check if element is visible

### Login Page (`src/pages/login_page.py`)

Specific methods for login page:
- `login(username, password)` - Perform login action
- `check_login_success()` - Verify login was successful

### Async Fixtures (`src/tests/conftest.py`)

The `vibe` fixture provides:
- Browser instance initialization
- Automatic cleanup after tests
- Headless browser option support

## Troubleshooting

### Common Issues

**Issue: `ModuleNotFoundError: No module named 'workflows'`**
- Ensure you're using the correct `pythonpath` in `pytest.ini`
- The path should be set to `src` directory

**Issue: `AttributeError: 'async_generator' object has no attribute 'go'`**
- Ensure `asyncio_mode = auto` is set in `pytest.ini`
- Make sure `pytest-asyncio` is installed

**Issue: Import errors**
- Verify all imports use relative paths from the `src` directory
- Check that all files have `__init__.py` in their directories

### Browser Launch Options

To run tests in headed mode (browser window visible):
- Edit `src/tests/conftest.py` and change `headless=False` to see the browser
- Default is `headless=False` for visibility during testing

## Development Workflow

1. **Create a new test file** in `src/tests/`
2. **Create corresponding page objects** in `src/pages/`
3. **Define workflows** in `src/workflows/`
4. **Run tests** using pytest commands
5. **Check the HTML report** for results

## Adding New Tests

### Example: Adding a New Test

1. Create page object in `src/pages/your_page.py`:

```python
from pages.base_page import BasePage

class YourPage(BasePage):
    async def do_something(self):
        await self.click("#element-id")
```

2. Create workflow in `src/workflows/your_workflow.py`:

```python
from config.dev_env import YOUR_URL
from pages.your_page import YourPage

async def your_workflow(vibe):
    page = YourPage(vibe)
    await page.navigate(YOUR_URL)
    await page.do_something()
```

3. Create test in `src/tests/test_your_test.py`:

```python
import pytest
from workflows.your_workflow import your_workflow

@pytest.mark.asyncio
async def test_your_feature(vibe):
    await your_workflow(vibe)
```

4. Run the test:

```bash
pytest src/tests/test_your_test.py -v
```

## Dependencies

- **pytest** (8.4.2+) - Testing framework
- **pytest-asyncio** (0.21.0+) - Async test support
- **pytest-html** (4.0.0+) - HTML report generation
- **vibium** - Browser automation library

See `requirements.txt` for exact versions.

## Useful Commands

```bash
# Activate virtual environment
source .venv/bin/activate

# Run all tests
pytest -v

# Run specific test
pytest src/tests/test_login.py::test_login -v

# Generate HTML report
pytest --html=report.html --self-contained-html -v

# Run tests without capture (see print statements)
pytest -v -s

# Run with markers
pytest -m asyncio -v

# Check Python version
python --version

# Deactivate virtual environment
deactivate
```

## References

- [Vibium Documentation](https://vibium.io/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-asyncio Documentation](https://pytest-asyncio.readthedocs.io/)
- [Python asyncio Documentation](https://docs.python.org/3/library/asyncio.html)

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the test output and HTML report
3. Ensure all dependencies are installed correctly
4. Verify environment variables are configured

## Author

Deepu Raja Gopal

## Last Updated

February 2026
