"""Session 9 – Selenium example from Chapter 8 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch08_dropdowns_checkboxes_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
try:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    dropdown = Select(driver.find_element(By.ID, "dropdown"))

    print([o.text for o in dropdown.options])        # → ['Please select an option', 'Option 1', 'Option 2']
    print(dropdown.first_selected_option.text)       # → Please select an option

    dropdown.select_by_visible_text("Option 2")
    print(dropdown.first_selected_option.text)       # → Option 2
    dropdown.select_by_value("1")
    print(dropdown.first_selected_option.get_attribute("value"))   # → 1
    print(dropdown.is_multiple)                      # → None (not a multiple select)
finally:
    driver.quit()
