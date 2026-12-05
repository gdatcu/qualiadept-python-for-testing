"""Session 8 – the offline examples from Chapter 2 (run and verified). Run with: python examples/ch02_w3c_protocol.py"""

# ---------- The offline lab from Chapter 4 (requires: pip install lxml) ----------
from lxml import html   # pip install lxml

# A simplified excerpt of the real OrangeHRM DOM: PIM > Employee List (December 2026)
PAGE = """<html><body>
<div class="oxd-table-filter">
  <h5 class="oxd-text oxd-text--h5 oxd-table-filter-title">Employee Information</h5>
  <form class="oxd-form">
    <div class="oxd-grid-item oxd-grid-item--gutters">
      <div class="oxd-input-group oxd-input-field-bottom-space" data-v-957b4417="">
        <div class="oxd-input-group__label-wrapper"><label class="oxd-label">Employee Id</label></div>
        <div><input class="oxd-input oxd-input--active" data-v-1f99f73c=""></div>
      </div>
    </div>
    <div class="oxd-grid-item oxd-grid-item--gutters">
      <div class="oxd-input-group oxd-input-field-bottom-space" data-v-957b4417="">
        <div class="oxd-input-group__label-wrapper"><label class="oxd-label">Employment Status</label></div>
        <div><div class="oxd-select-wrapper"><div class="oxd-select-text oxd-select-text--active">
          <div class="oxd-select-text-input" tabindex="0">-- Select --</div></div></div></div>
      </div>
    </div>
    <div class="oxd-form-actions">
      <button type="reset" class="oxd-button oxd-button--medium oxd-button--ghost"> Reset </button>
      <button type="submit" class="oxd-button oxd-button--medium oxd-button--secondary orangehrm-left-space"> Search </button>
    </div>
  </form>
</div>
<div class="oxd-table orangehrm-employee-list" role="table">
  <div class="oxd-table-header" role="rowgroup">
    <div class="oxd-table-row oxd-table-row--with-border" role="row">
      <div class="oxd-table-header-cell" role="columnheader">Id</div>
      <div class="oxd-table-header-cell" role="columnheader">First (&amp; Middle) Name</div>
      <div class="oxd-table-header-cell" role="columnheader">Last Name</div>
    </div>
  </div>
  <div class="oxd-table-body">
    <div class="oxd-table-card">
      <div class="oxd-table-row oxd-table-row--with-border oxd-table-row--clickable" role="row">
        <div class="oxd-table-cell" role="cell"><div>0420</div></div>
        <div class="oxd-table-cell" role="cell"><div>Lucas</div></div>
        <div class="oxd-table-cell" role="cell"><div>Andrade</div></div>
        <div class="oxd-table-cell" role="cell">
          <button class="oxd-icon-button"><i class="oxd-icon bi-trash"></i></button>
          <button class="oxd-icon-button"><i class="oxd-icon bi-pencil-fill"></i></button>
        </div>
      </div>
    </div>
    <div class="oxd-table-card">
      <div class="oxd-table-row oxd-table-row--with-border oxd-table-row--clickable" role="row">
        <div class="oxd-table-cell" role="cell"><div>0421</div></div>
        <div class="oxd-table-cell" role="cell"><div>John</div></div>
        <div class="oxd-table-cell" role="cell"><div>Tester2806</div></div>
        <div class="oxd-table-cell" role="cell">
          <button class="oxd-icon-button"><i class="oxd-icon bi-trash"></i></button>
          <button class="oxd-icon-button"><i class="oxd-icon bi-pencil-fill"></i></button>
        </div>
      </div>
    </div>
  </div>
</div>
</body></html>"""

doc = html.document_fromstring(PAGE)

def show(xpath):
    """Prints how many elements an XPath finds in the offline lab."""
    found = doc.xpath(xpath)
    print(f"{len(found)} element(s)  {xpath}")
    return found


class NoSuchElementException(Exception):
    """The same idea as selenium.common.exceptions.NoSuchElementException."""


def find_element(xpath):
    found = doc.xpath(xpath)
    if not found:
        raise NoSuchElementException(f"no such element: {xpath}")
    return found[0]            # as in Selenium: the FIRST element, even if there are several


def find_elements(xpath):
    return doc.xpath(xpath)    # a list, possibly empty, NEVER an exception

# -------------------- Example 1 --------------------
import json

# The request sent by find_element(By.CSS_SELECTOR, "input[name='username']")
request_body = {"using": "css selector", "value": "input[name='username']"}
print("POST /session/7f3c.../element")
print(json.dumps(request_body))

# A typical answer from chromedriver: the element is identified by a standard key
W3C_ELEMENT_KEY = "element-6066-11e4-a52e-4f735466cecf"
response = {"value": {W3C_ELEMENT_KEY: "f.4A1C...d.9E2B.e.12"}}
element_id = response["value"][W3C_ELEMENT_KEY]
print("Element ID:", element_id)
# → POST /session/7f3c.../element
# → {"using": "css selector", "value": "input[name='username']"}
# → Element ID: f.4A1C...d.9E2B.e.12

# -------------------- Example 2 --------------------
# The real values of the constants in selenium.webdriver.common.by.By
W3C_STRATEGIES = {
    "ID": "id", "NAME": "name", "CLASS_NAME": "class name", "TAG_NAME": "tag name",
    "LINK_TEXT": "link text", "PARTIAL_LINK_TEXT": "partial link text",
    "CSS_SELECTOR": "css selector", "XPATH": "xpath",
}
for const, value in W3C_STRATEGIES.items():
    print(f"By.{const:<18} -> {value!r}")
# → By.ID                 -> 'id'
# → By.NAME               -> 'name'
# → By.CLASS_NAME         -> 'class name'
# → By.TAG_NAME           -> 'tag name'
# → By.LINK_TEXT          -> 'link text'
# → By.PARTIAL_LINK_TEXT  -> 'partial link text'
# → By.CSS_SELECTOR       -> 'css selector'
# → By.XPATH              -> 'xpath'
