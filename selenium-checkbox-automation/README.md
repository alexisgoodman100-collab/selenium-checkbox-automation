# Selenium Checkbox Automation

## Overview
Automated web testing project using **Selenium** with Python `unittest`.  
Interacts with checkboxes on [The Internet - Checkboxes](https://the-internet.herokuapp.com/checkboxes).  
Demonstrates separation of automation logic from test execution, reusable functions, and unit testing best practices.

---

## Project Structure
- `checkbox_automation.py` – Contains reusable automation functions:
  - `created_driver()` – Initializes Chrome WebDriver.
  - `open_page(driver)` – Navigates to the checkbox page.
  - `wait_for_checkbox_two(driver)` – Explicit wait for checkbox 2.
  - `click_checkbox_one(driver)` – Clicks checkbox 1.
  - `unclick_checkbox_two(driver)` – Unchecks checkbox 2.

- `checkbox_Test.py` – Unit tests:
  - Uses Python `unittest`.
  - `setUp()` / `tearDown()` manage browser lifecycle.
  - Each test method calls automation functions to validate checkbox interactions.

---

## Technologies
- Python 3.x  
- Selenium WebDriver  
- Chrome / ChromeDriver  
- `unittest` for test management  

---

## Highlights
- Clean separation of automation logic and test code.  
- Uses explicit waits for reliable interaction with web elements.  
- Designed for maintainability and easy expansion with additional test cases.  
- Demonstrates professional-quality unit testing and automation practices.  

---

## Key Skills Demonstrated
- Web automation using Selenium WebDriver  
- Python programming for reusable functions and test design  
- Unit testing principles with Python `unittest`  
- Explicit waits and element interaction strategies  
- Clean code structure and modular design  
- Problem-solving for timing and reliability issues in web tests  

---

## Usage
- Automation functions can be imported and reused in other test suites.  
- Unit tests can be executed via:
```bash
python -m unittest checkbox_Test.py
