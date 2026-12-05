"""Session 9 – Selenium example from Chapter 8 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch08_dropdowns_checkboxes_2.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    # Setup: log in as Admin, then open PIM > Employee List
    wait = WebDriverWait(driver, 15)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_contains("/dashboard"))
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList")
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-table-card")))

    # --- The example from the course ---
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.wait import WebDriverWait

    # We assume a logged-in driver, on the PIM > Employee List page
    wait = WebDriverWait(driver, 10)
    group = ("//label[normalize-space()='Employment Status']/ancestor::div"
             "[contains(concat(' ', normalize-space(@class), ' '), ' oxd-input-group ')]")
    field = (By.XPATH, group + "//div[contains(concat(' ', normalize-space(@class), ' '), ' oxd-select-text-input ')]")
    option = (By.XPATH, "//div[@role='listbox']//div[@role='option'][normalize-space()='Full-Time Permanent']")

    wait.until(EC.element_to_be_clickable(field)).click()            # opens the list
    wait.until(EC.element_to_be_clickable(option)).click()           # picks the option
    wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "div[role='listbox']")))
    print(driver.find_element(*field).text)                          # → Full-Time Permanent
finally:
    driver.quit()

