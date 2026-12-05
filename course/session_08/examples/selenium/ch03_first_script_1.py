"""Session 8 – Selenium example from Chapter 3 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch03_first_script_1.py"""
from selenium import webdriver

driver = webdriver.Chrome()          # Selenium Manager finds the driver automatically
try:
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    print(driver.title)              # → OrangeHRM
    print(driver.current_url)        # → https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
finally:
    driver.quit()                    # closes ALL windows and the driver process
