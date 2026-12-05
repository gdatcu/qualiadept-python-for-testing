"""Session 9 – Selenium example from Chapter 7 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch07_iframes_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/iframe")
    print(driver.find_elements(By.ID, "tinymce"))           # → []  (we are outside the iFrame)

    wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "mce_0_ifr")))
    print(driver.find_element(By.ID, "tinymce").text)       # → Your content goes here.

    driver.switch_to.default_content()
    print(driver.find_element(By.TAG_NAME, "h3").text)      # → An iFrame containing the TinyMCE WYSIWYG Editor

    driver.get("https://the-internet.herokuapp.com/nested_frames")
    driver.switch_to.frame("frame-top")
    driver.switch_to.frame("frame-middle")
    print(driver.find_element(By.ID, "content").text)       # → MIDDLE
    driver.switch_to.default_content()
    driver.switch_to.frame("frame-bottom")
    print(driver.find_element(By.TAG_NAME, "body").text)    # → BOTTOM
finally:
    driver.quit()
