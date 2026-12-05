"""Session 9 – Selenium example from Chapter 3 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch03_implicit_wait_1.py"""
from selenium import webdriver

driver = webdriver.Chrome()
driver.implicitly_wait(10)       # applies to EVERY find_element / find_elements call in the session
