"""Session 8 – Selenium example from Chapter 8 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch08_interactions_2.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    # Setup: open the login page and wait for the form (details in Session 9)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.NAME, "username")))

    # --- The example from the course ---
    username = driver.find_element(By.NAME, "username")
    username.send_keys("Admin")

    print(repr(username.text))                        # → ''        (an input has no visible text)
    print(username.get_attribute("value"))            # → Admin     (the current property)
    print(username.get_property("value"))             # → Admin     (the current property, explicitly)
    print(username.get_dom_attribute("value"))        # → None      (the attribute does not exist in the HTML)
    print(username.get_dom_attribute("placeholder"))  # → Username
finally:
    driver.quit()

