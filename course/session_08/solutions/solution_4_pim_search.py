CSS, XPATH = "css selector", "xpath"   # the real values of selenium.webdriver.common.by.By
ID_FIELD = ("//label[normalize-space()='Employee Id']/ancestor::div"
            "[contains(concat(' ', normalize-space(@class), ' '), ' oxd-input-group ')]//input")


# --- The simulated driver (do not modify) ---
class FakeElement:
    def __init__(self, text="", on_click=None, children=None):
        self.text, self.value = text, ""
        self._on_click, self._children = on_click, children or []

    def clear(self):
        self.value = ""

    def send_keys(self, text):
        self.value += text

    def click(self):
        if self._on_click:
            self._on_click()

    def find_elements(self, by, value):
        return self._children if (by, value) == (CSS, ".oxd-table-cell") else []


class FakePimDriver:
    EMPLOYEES = [("0420", "Lucas", "Andrade"), ("0421", "John", "Tester2806"), ("0422", "John", "Tester571")]

    def __init__(self):
        self.id_field = FakeElement()
        self.search_button = FakeElement("Search", on_click=self._search)
        self.rows = self._rows(self.EMPLOYEES)

    def _rows(self, employees):
        return [FakeElement(children=[FakeElement(cell) for cell in e]) for e in employees]

    def _search(self):
        wanted = self.id_field.value.strip()
        self.rows = self._rows([e for e in self.EMPLOYEES if not wanted or e[0] == wanted])

    def find_element(self, by, value):
        if (by, value) == (XPATH, ID_FIELD):
            return self.id_field
        if (by, value) == (CSS, "button[type='submit']"):
            return self.search_button
        raise LookupError(f"no such element: {value}")

    def find_elements(self, by, value):
        return self.rows if (by, value) == (CSS, ".oxd-table-card") else []


class EmployeeSearchPanel:
    EMPLOYEE_ID = (XPATH, ID_FIELD)
    SEARCH = (CSS, "button[type='submit']")
    ROWS = (CSS, ".oxd-table-card")
    CELLS = (CSS, ".oxd-table-cell")

    def __init__(self, driver):
        self.driver = driver

    def search_by_id(self, emp_id):
        field = self.driver.find_element(*self.EMPLOYEE_ID)
        field.clear()
        field.send_keys(emp_id)
        self.driver.find_element(*self.SEARCH).click()

    def result_ids(self):
        rows = self.driver.find_elements(*self.ROWS)
        return [row.find_elements(*self.CELLS)[0].text for row in rows]
