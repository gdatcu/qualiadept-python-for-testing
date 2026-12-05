"""Session 8 – Selenium example from Chapter 5 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch05_css_on_pim_1.py"""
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

    # We assume a driver that is already logged in, on the PIM > Employee List page
    search_btn = driver.find_element(By.CSS_SELECTOR, "button[type='reset'] + button")
    id_cells = driver.find_elements(By.CSS_SELECTOR, ".oxd-table-card .oxd-table-cell:nth-child(2)")
    pim_link = driver.find_element(By.CSS_SELECTOR, "a[href$='viewPimModule']")

    print(search_btn.text)                   # → Search
    print([c.text for c in id_cells][:2])    # the first two IDs in the table (they change from hour to hour)
    print(pim_link.text)                     # → PIM
finally:
    driver.quit()

