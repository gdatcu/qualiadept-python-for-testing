"""Session 8 – the offline examples from Chapter 6 (run and verified). Run with: python examples/ch06_relative_xpath.py"""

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
ABSOLUTE = "/html/body/div[2]/div[2]/div[1]/div/div[1]/div"
RELATIVE = "//div[@role='cell']/div[normalize-space()='0420']"

print([e.text_content() for e in doc.xpath(ABSOLUTE)])   # → ['0420']
print([e.text_content() for e in doc.xpath(RELATIVE)])   # → ['0420']

# The same page, after the front-end team adds a banner at the top
PAGE_V2 = PAGE.replace("<body>", '<body><div class="oxd-alert">Maintenance tonight</div>', 1)
doc_v2 = html.document_fromstring(PAGE_V2)

print([e.text_content() for e in doc_v2.xpath(ABSOLUTE)])   # → []
print([e.text_content() for e in doc_v2.xpath(RELATIVE)])   # → ['0420']

# -------------------- Example 2 --------------------
show("//button[text()='Search']")
show("//button[normalize-space()='Search']")
show("//button[contains(., 'Search')]")
# → 0 element(s)  //button[text()='Search']
# → 1 element(s)  //button[normalize-space()='Search']
# → 1 element(s)  //button[contains(., 'Search')]

# -------------------- Example 3 --------------------
# From the visible label to the field next to it, through the common ancestor
show("//label[normalize-space()='Employee Id']/parent::div/following-sibling::div//input")
show("//label[normalize-space()='Employee Id']/ancestor::div[@class='oxd-input-group oxd-input-field-bottom-space']//input")
# → 1 element(s)  //label[normalize-space()='Employee Id']/parent::div/following-sibling::div//input
# → 1 element(s)  //label[normalize-space()='Employee Id']/ancestor::div[@class='oxd-input-group oxd-input-field-bottom-space']//input

# -------------------- Example 4 --------------------
TRAP = "//label[normalize-space()='Employment Status']/ancestor::div[contains(@class,'oxd-input-group')]"
for el in doc.xpath(TRAP):
    print(el.get("class"))
# → oxd-input-group oxd-input-field-bottom-space
# → oxd-input-group__label-wrapper

# -------------------- Example 5 --------------------
TOKEN = ("//label[normalize-space()='Employment Status']/ancestor::div"
         "[contains(concat(' ', normalize-space(@class), ' '), ' oxd-input-group ')]")
for el in doc.xpath(TOKEN):
    print(el.get("class"))
# → oxd-input-group oxd-input-field-bottom-space

# -------------------- Example 6 --------------------
show("//div[@role='row'][2]")
show("(//div[@role='row'])[2]")
# → 0 element(s)  //div[@role='row'][2]
# → 1 element(s)  (//div[@role='row'])[2]

# -------------------- Example 7 --------------------
row = doc.xpath("//div[@role='row'][.//div[normalize-space()='0421']]")[0]
cells = [c.text_content().strip() for c in row.xpath(".//div[@role='cell']")]
print(cells)
# → ['0421', 'John', 'Tester2806', '']
