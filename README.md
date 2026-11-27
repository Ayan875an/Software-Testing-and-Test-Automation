# Login Test Case Design & Selenium Automation

## 1. Project Overview

This project focuses on testing the login functionality of the SauceDemo website using Python and Selenium WebDriver.

Five login test cases were designed and documented in an Excel sheet. One test case was automated using Selenium WebDriver with Python and Pytest.

## 2. Objective

- Design test cases for login functionality.
- Identify positive and negative login scenarios.
- Document test cases with expected results.
- Automate at least one login test case using Selenium.
- Implement a basic Page Object Model (POM) structure.
- Execute the automation script using Pytest.

## 3. Website Under Test

**Website:** SauceDemo

**URL:** https://www.saucedemo.com/

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution |
| Chrome Browser | Browser under test |
| GitHub | Version control and project hosting |

## 5. Test Cases

Five test cases were designed for validating the login functionality of SauceDemo.

| Test Case No. | Action / Description | Input | Expected Result |
|---|---|---|---|
| TC001 | Open the browser and enter the URL. | https://www.saucedemo.com | SauceDemo login page should be displayed. |
| TC002 | Enter valid username and password and click the Login button. | Username: `standard_user` Password: `secret_sauce` | SauceDemo product page should be displayed. |
| TC003 | Enter invalid username and password and click the Login button. | Username: `user` Password: `secret` | An error message should be displayed. |
| TC004 | Leave both username and password fields blank and click the Login button. | Username: Blank Password: Blank | A validation message should be displayed. |
| TC005 | Enter valid username and invalid password and click the Login button. | Username: `standard_user` Password: `secret` | An error message should be displayed. |

**Test Case Documentation:** `Loginpage_testcase.xlsx`

## 6. Test Design Approach

ChatGPT was used to generate login test scenarios covering valid credentials, invalid credentials, and empty input fields.

The generated scenarios were reviewed, selected, and documented in Excel.

## 7. Automation Implementation

**Automated Test Case: TC002 – Successful Login**

Test steps:

1. Launch the Chrome browser.
2. Navigate to the SauceDemo website.
3. Locate the username field.
4. Enter `standard_user`.
5. Locate the password field.
6. Enter `secret_sauce`.
7. Click the Login button.
8. Verify that the product inventory page is displayed.

### Page Object Model Structure

- **BasePage:** Contains reusable methods for interacting with web elements, including explicit waits.
- **LoginPage:** Contains login-related methods.
- **test_login.py:** Contains the automated login test.
- **conftest.py:** Contains the Pytest fixture for browser initialization and website navigation.

## 8. Project Structure

```text
Login-Test-Automation/
│
├── INT2/
│   ├── basepage/
│   │   └── basepage.py
│   ├── pages/
│   │   └── login_page.py
│   └── test/
│       ├── conftest.py
│       └── test_login.py
│
├── Loginpage_testcase.xlsx
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Installation and Execution Steps

### Prerequisites

- Python 3.10 or above
- Google Chrome browser
- pip package manager

### Step 1: Clone the repository

```bash
git clone https://github.com/Ayan875an/Software-Testing-and-Test-Automation
```

### Step 2: Navigate to the project directory

```bash
cd Login-Test-Automation
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Execute the automation script

```bash
python -m pytest -v INT2/test/test_login.py
```

### Step 5: Check the execution result

Pytest displays the execution status in the terminal.

## 10. Test Execution Summary

| Test Case | Execution Type |
|---|---|
| TC001 | Documented test scenario |
| TC002 | Automated using Selenium |
| TC003 | Documented test scenario |
| TC004 | Documented test scenario |
| TC005 | Documented test scenario |

Only TC002 is automated as part of this project. The remaining test cases are documented in the Excel sheet.

## 11. Conclusion

This project demonstrates login functionality testing using Python, Selenium WebDriver, and Pytest. It covers test case design, test documentation, browser automation, and basic Page Object Model implementation.

**Project Type:** Software Testing and Automation
