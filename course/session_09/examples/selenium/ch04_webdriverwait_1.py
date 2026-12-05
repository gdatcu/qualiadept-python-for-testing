"""Session 9 – Selenium example from Chapter 4 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch04_webdriverwait_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    # Setup: open the OrangeHRM login page and wait for the form
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.NAME, "username")))

    # --- The example from the course ---
    from selenium.common.exceptions import TimeoutException
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.wait import WebDriverWait

    wait = WebDriverWait(driver, timeout=10, poll_frequency=0.5)
    login = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")),
                       "The Login button did not become clickable within 10 s")
    login.click()
finally:
    driver.quit()

