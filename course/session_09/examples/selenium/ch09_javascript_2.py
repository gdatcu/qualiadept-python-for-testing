"""Session 9 – Selenium example from Chapter 9 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch09_javascript_2.py"""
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
    from selenium.webdriver.common.action_chains import ActionChains
    from selenium.webdriver.common.by import By

    footer = driver.find_element(By.TAG_NAME, "footer")

    # Option 1: JavaScript, the element ends up in the middle of the screen
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", footer)

    # Option 2: scroll by a number of pixels
    driver.execute_script("window.scrollBy(0, 600);")
    print(driver.execute_script("return window.pageYOffset"))

    # Option 3: the Actions API (Selenium 4), scrolling “like the mouse wheel”
    ActionChains(driver).scroll_to_element(footer).perform()
finally:
    driver.quit()

