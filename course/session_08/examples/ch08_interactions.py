"""Session 8 – the offline examples from Chapter 8 (run and verified). Run with: python examples/ch08_interactions.py"""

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
old_ref = find_element("//button[normalize-space()='Search']")
doc = html.document_fromstring(PAGE)            # the page is re-rendered: a new DOM, the same content

print(old_ref.getroottree().getroot() is doc)   # → False
new_ref = find_element("//button[normalize-space()='Search']")
print(old_ref is new_ref)                       # → False
print(new_ref.text_content().strip())           # → Search
