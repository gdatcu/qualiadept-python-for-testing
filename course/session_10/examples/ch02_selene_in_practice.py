"""Session 10 – the examples from Chapter 2. Requires: pip install -r requirements.txt, Chrome and an internet connection (OrangeHRM demo)."""

# -------------------- Example 1 --------------------
from selene import browser, be, have

browser.config.base_url = "https://opensource-demo.orangehrmlive.com"
browser.config.timeout = 6

browser.open("/web/index.php/auth/login")
browser.element("[name=username]").should(be.visible).type("Admin")
browser.element("[name=password]").type("admin123").press_enter()
browser.element("h6.oxd-topbar-header-breadcrumb-module").should(have.exact_text("Dashboard"))
print("Logged in")   # → Logged in

# -------------------- Example 2 --------------------
from selene import browser, have

header = browser.element("h6.oxd-topbar-header-breadcrumb-module")   # nothing is looked up yet

browser.open("/web/index.php/auth/login")
browser.element("[name=username]").type("Admin")
browser.element("[name=password]").type("admin123")
browser.element("button[type=submit]").click()

header.should(have.exact_text("Dashboard"))   # only now is the title looked up, patiently
print("The title appeared")   # → The title appeared

# -------------------- Example 3 --------------------
from selene import browser, have

browser.config.timeout = 4                        # global: for every wait

browser.open("/web/index.php/auth/login")
browser.element("[name=username]").type("Admin")
browser.element("[name=password]").type("admin123").press_enter()

header = browser.element("h6.oxd-topbar-header-breadcrumb-module")
header.with_(timeout=10).should(have.exact_text("Dashboard"))   # only for this check
print("Done")   # → Done

# -------------------- Example 4 --------------------
from selene import browser, be, have

menu = browser.all(".oxd-main-menu-item")
menu.should(have.size_greater_than(5))
menu.element_by(have.exact_text("PIM")).click()

browser.element("h6.oxd-topbar-header-breadcrumb-module").should(have.exact_text("PIM"))
browser.all(".oxd-table-card").first.should(be.visible)
print("The employee list is displayed")   # → The employee list is displayed

# -------------------- Example 5 --------------------
from selene import browser
from selenium import webdriver

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")           # no window, as in CI
options.add_argument("--window-size=1440,900")

browser.config.driver_options = options
browser.config.base_url = "https://opensource-demo.orangehrmlive.com"
browser.config.timeout = 8
browser.config.save_screenshot_on_failure = True  # default: True
print(options.arguments)   # → ['--headless=new', '--window-size=1440,900']
