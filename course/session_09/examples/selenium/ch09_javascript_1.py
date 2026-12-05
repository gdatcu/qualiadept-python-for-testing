"""Session 9 – Selenium example from Chapter 9 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch09_javascript_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

DEMO_PAGE = ("data:text/html,<title>Demo</title><body><button type='submit'>Login</button>"
             "<div style='height:3000px'></div><footer>Footer</footer></body>")

driver = webdriver.Chrome(options=webdriver.ChromeOptions())
driver.set_window_size(1920, 1080)
try:
    # Setup: a minimal page, with a “Login” button and a footer 3000 px down
    driver.get(DEMO_PAGE)

    # --- The example from the course ---
    from selenium.webdriver.common.by import By

    # Return values: numbers, strings, lists, dictionaries, even elements
    print(driver.execute_script("return document.readyState"))            # → complete
    print(driver.execute_script("return window.innerWidth > 1000"))        # → True (with --window-size=1920,1080)

    # The arguments reach JavaScript as arguments[0], arguments[1], ...
    button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    print(driver.execute_script("return arguments[0].innerText.trim()", button))   # → Login
finally:
    driver.quit()

