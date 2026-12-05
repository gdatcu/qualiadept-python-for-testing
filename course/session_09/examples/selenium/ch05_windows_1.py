"""Session 9 – Selenium example from Chapter 5 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch05_windows_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/windows")
    original = driver.current_window_handle
    known = set(driver.window_handles)

    driver.find_element(By.LINK_TEXT, "Click Here").click()
    wait.until(EC.number_of_windows_to_be(len(known) + 1))
    new_handle = (set(driver.window_handles) - known).pop()
    driver.switch_to.window(new_handle)

    wait.until(EC.title_is("New Window"))
    print(driver.find_element(By.TAG_NAME, "h3").text)    # → New Window

    driver.close()                                         # closes ONLY the new window
    driver.switch_to.window(original)
    print(driver.find_element(By.TAG_NAME, "h3").text)    # → Opening a new window
finally:
    driver.quit()
