"""FakeDriver – a test double (fake + spy) for the browser. Simulates the OrangeHRM login, without a real browser.

It has the same methods the pages use: get, type, click, text_of and the current_url attribute.
In Session 8 we replace it with an adapter over Selenium WebDriver, without changing the pages.
"""


class FakeDriver:
    BASE = "https://opensource-demo.orangehrmlive.com/web/index.php"
    USERS = {"Admin": "admin123"}
    MENU_TARGETS = {"pim": "/pim/viewEmployeeList", "leave": "/leave/viewLeaveList"}

    def __init__(self):
        self.current_url = ""
        self._fields = {}
        self._texts = {}
        self.actions = []      # the spy: everything that happened, in order

    def get(self, url: str) -> None:
        self.current_url = url
        self._fields.clear()
        self._texts.clear()
        self.actions.append("GET " + url.replace(self.BASE, ""))

    def type(self, selector: str, text: str) -> None:
        self._fields[selector] = text
        shown = "***" if "password" in selector else text      # never write passwords to the log!
        self.actions.append(f"TYPE {selector} <- {shown!r}")

    def click(self, selector: str) -> None:
        self.actions.append(f"CLICK {selector}")
        if selector == "button[type='submit']" and self.current_url.endswith("/auth/login"):
            user = self._fields.get("input[name='username']", "")
            password = self._fields.get("input[name='password']", "")
            if not user or not password:
                self._texts[".oxd-input-field-error-message"] = "Required"
            elif self.USERS.get(user) == password:
                self.get(self.BASE + "/dashboard/index")
                self._texts["h6.oxd-topbar-header-breadcrumb-module"] = "Dashboard"
            else:
                self._texts[".oxd-alert-content-text"] = "Invalid credentials"
        for module, path in self.MENU_TARGETS.items():
            if selector == f"a.oxd-main-menu-item[href*='{module}']":
                self.get(self.BASE + path)

    def text_of(self, selector: str) -> str:
        return self._texts.get(selector, "")
