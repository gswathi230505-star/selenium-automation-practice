# 🧪 Selenium Automation Practice – OrangeHRM

A practice automation project using **Selenium WebDriver + Python + Pytest** following the **Page Object Model (POM)** design pattern.

---

## 📌 Project Overview

| Detail | Info |
|---|---|
| Website Under Test | [OrangeHRM Demo](https://opensource-demo.orangehrmlive.com) |
| Module Tested | Login Page |
| Total Test Cases | 6 |
| Test Types | Functional, Negative, Boundary |
| Framework | Pytest + Selenium WebDriver |
| Design Pattern | Page Object Model (POM) |

---

## 🛠️ Tech Stack

- **Language:** Python
- **Automation Tool:** Selenium WebDriver
- **Test Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Locator Strategies:** XPath, CSS Selectors, By.NAME
- **Waits Used:** Explicit Waits (`WebDriverWait`)
- **Browser:** Google Chrome (ChromeDriver)
- **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
selenium-practice/
│
├── test_orangehrm_login.py    # Test cases + POM class
├── requirements.txt           # Dependencies
└── README.md                  # Project documentation
```

---

## ✅ Test Cases Covered

| TC ID | Test Case | Type | Expected Result |
|---|---|---|---|
| TC001 | Valid login with correct credentials | Positive | Dashboard visible |
| TC002 | Login with invalid username | Negative | Error message shown |
| TC003 | Login with invalid password | Negative | Error message shown |
| TC004 | Login with empty username | Negative | Validation error |
| TC005 | Login with empty password | Negative | Validation error |
| TC006 | Login with both fields empty | Negative | Validation error |

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/selenium-practice.git

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run all tests
pytest test_orangehrm_login.py -v

# 4. Run with HTML report
pytest test_orangehrm_login.py -v --html=report.html
```

---

## 🐛 Defect Reporting

Defects found during testing are logged with:
- **Defect ID**
- **Steps to Reproduce**
- **Expected vs Actual Result**
- **Severity & Priority**
- **Status** (following Defect Life Cycle: New → Assigned → Fixed → Verified → Closed)

---

## 👩‍💻 Author

**Swathi G** — Python Developer & QA Automation Tester  
📧 gswathi230505@gmail.com
