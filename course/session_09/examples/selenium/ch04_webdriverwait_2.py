"""Session 9 – Selenium example from Chapter 4 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch04_webdriverwait_2.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    # Wrong: the element already exists (hidden), so “presence” is satisfied immediately
    hidden = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#finish h4")))
    print(repr(hidden.text))         # → ''  (the text of a hidden element is empty)

    # Right: we wait for it to become visible
    shown = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4")))
    print(shown.text)                # → Hello World!
finally:
    driver.quit()
