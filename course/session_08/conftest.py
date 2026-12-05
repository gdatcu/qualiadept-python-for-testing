# conftest.py
import os
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "1") == "1":         # headless by default; HEADLESS=0 to see the browser
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--lang=en-US")
    drv = webdriver.Chrome(options=options)
    yield drv                                      # the test runs here
    drv.quit()                                     # teardown: runs even if the test failed
