"""Session 10 – the examples from Chapter 3. Requires: pip install -r requirements.txt, Chrome and an internet connection (OrangeHRM demo)."""

# -------------------- Example 1 --------------------
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "https://opensource-demo.orangehrmlive.com"

driver = webdriver.Chrome()                      # Selenium Manager downloads chromedriver by itself
wait = WebDriverWait(driver, 10)
try:
    driver.get(BASE + "/web/index.php/auth/login")
    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type=submit]").click()
    wait.until(EC.url_contains("/dashboard"))
    header = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")))
    assert header.text == "Dashboard", f"Unexpected title: {header.text!r}"
finally:
    driver.quit()

# -------------------- Example 2 --------------------
from selene import browser, be, have

browser.config.base_url = "https://opensource-demo.orangehrmlive.com"

browser.open("/web/index.php/auth/login")
browser.element("[name=username]").should(be.visible).type("Admin")
browser.element("[name=password]").type("admin123")
browser.element("button[type=submit]").click()
browser.should(have.url_containing("/dashboard"))
browser.element("h6.oxd-topbar-header-breadcrumb-module").should(have.exact_text("Dashboard"))
print("The same scenario, Selene style")   # → The same scenario, Selene style

# -------------------- Example 3 --------------------
from selene import browser

driver = browser.driver                  # the Selenium WebDriver object underneath Selene
png = driver.get_screenshot_as_png()     # every Selenium method remains available
print(png[:4] == b"\x89PNG")             # → True
