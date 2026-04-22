# Test Automation Framework

This is a web and API test automation framework using Python, pytest, Playwright, and Behave with Page Object Model.

## Configuration

The framework uses a centralized configuration system to manage multiple test environments and user credentials.

### Config Files
- `tests/config.yaml`: Main configuration file with environments, users, and test data
- `tests/config.py`: Python interface for loading and accessing configuration

### Environment Variables
Set the test environment:
```bash
export TEST_ENV=staging
```

Set credentials (recommended for sensitive data):
```bash
export ADMIN_PASSWORD=your_password
export TEST_PASSWORD=test123
export API_KEY=your_api_key
```

### Configuration Structure
```yaml
environments:
  dev:
    base_url: "https://dev.example.com"
    api_url: "https://dev-api.example.com"
    browser: "chromium"
    headless: false

users:
  admin:
    username: "admin@example.com"
    password: "${ADMIN_PASSWORD}"

test_data:
  new_user:
    name: "John Doe"
    username: "johndoe"
    email: "john@example.com"
```

### Supported Environments
- `dev`: Development environment
- `staging`: Staging environment  
- `prod`: Production environment

The framework automatically uses the environment specified by `TEST_ENV` or defaults to `dev`.

## Running Tests

### Pytest
Run pytest tests:
```bash
pytest
```

Run pytest tests with HTML report:
```bash
pytest --html=reports/pytest_report.html --self-contained-html
```

Run pytest tests with Allure report:
```bash
pytest --alluredir=reports/allure-results
allure generate reports/allure-results --clean --output reports/allure-report
allure open reports/allure-report
```

### Behave
Run BDD tests:
```bash
behave
```

Run BDD tests with Allure report:
```bash
behave --format allure_behave.formatter:AllureFormatter --out reports/allure-results
allure generate reports/allure-results --clean --output reports/allure-report
allure open reports/allure-report
```

Run specific feature:
```bash
behave tests/features/api.feature
```

## Reports

Test reports are generated in the `reports/` directory:

- `pytest_report.html`: HTML report for pytest tests
- `allure-results/`: Raw data for Allure reports
- `allure-report/`: Generated Allure HTML report

Reports include test results, execution times, failure details, and screenshots.

To view Allure reports:
```bash
allure open reports/allure-report
```

## Project Structure

- `tests/`: Test directory
  - `config.yaml`: Configuration file for environments and users
  - `config.py`: Configuration loader
  - `features/`: Behave feature files (login.feature, api.feature)
  - `steps/`: Behave step definitions (login_steps.py, api_steps.py)
  - `pages/`: Page Object classes
  - `api/`: API client classes and tests
  - `conftest.py`: Pytest fixtures
  - `environment.py`: Behave environment setup

## Page Object Model

Page objects are located in `tests/pages/`. Each page has methods to interact with elements on that page.

## API Testing

API clients are in `tests/api/`. Use the `APIClient` base class for making HTTP requests.