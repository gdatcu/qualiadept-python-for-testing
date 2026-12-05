"""Session 8 – Selenium example from Chapter 3 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch03_first_script_2.py"""
from selenium import webdriver

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")          # no visible window (the modern headless mode)
options.add_argument("--window-size=1920,1080") # the same resolution on the laptop and in CI
options.add_argument("--lang=en-US")            # interface language, for predictable texts
options.page_load_strategy = "normal"           # the default; other values: "eager", "none"

driver = webdriver.Chrome(options=options)
try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    print(driver.title)                          # → The Internet
    print(driver.get_window_size())              # → {'width': 1920, 'height': 1080}
finally:
    driver.quit()
