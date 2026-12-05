"""Session 8 – Selenium example from Chapter 4 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch04_locator_strategies_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
try:
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.implicitly_wait(10)  # only for this first example; in Session 9 we replace it with explicit waits

    username = driver.find_element(By.NAME, "username")
    password = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    login_btn = driver.find_element(By.CLASS_NAME, "orangehrm-login-button")
    title = driver.find_element(By.TAG_NAME, "h5")
    forgot = driver.find_element(By.XPATH, "//p[normalize-space()='Forgot your password?']")

    print(title.text)                                # → Login
    print(username.get_attribute("placeholder"))     # → Username
    print(login_btn.text)                            # → Login
    print(forgot.text)                               # → Forgot your password?
finally:
    driver.quit()
