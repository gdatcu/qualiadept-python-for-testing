# tests/ui/test_smoke.py
def test_login_page_opens(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    assert driver.title == "OrangeHRM"
    assert "/auth/login" in driver.current_url
