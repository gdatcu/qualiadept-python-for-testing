# src/pages/internet_pages.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

from pages_selenium.web_base_page import WebBasePage


class InternetPage(WebBasePage):
    BASE_URL = "https://the-internet.herokuapp.com"


class AlertsPage(InternetPage):
    PATH = "/javascript_alerts"
    RESULT = (By.ID, "result")

    def _trigger(self, button_text):
        self.click((By.XPATH, f"//button[normalize-space()='{button_text}']"))
        return self.wait.until(EC.alert_is_present(), "the alert did not appear")

    def accept_alert(self):
        alert = self._trigger("Click for JS Alert")
        text = alert.text
        alert.accept()
        return text

    def answer_confirm(self, accept):
        alert = self._trigger("Click for JS Confirm")
        text = alert.text
        if accept:
            alert.accept()
        else:
            alert.dismiss()
        return text

    def answer_prompt(self, answer):
        alert = self._trigger("Click for JS Prompt")
        alert.send_keys(answer)
        alert.accept()

    def result(self):
        return self.text_of(self.RESULT)


class WindowsPage(InternetPage):
    PATH = "/windows"
    LINK = (By.LINK_TEXT, "Click Here")
    HEADING = (By.TAG_NAME, "h3")

    def open_new_window(self):
        original = self.driver.current_window_handle
        known = set(self.driver.window_handles)
        self.click(self.LINK)
        self.wait.until(EC.number_of_windows_to_be(len(known) + 1), "the new window did not open")
        new_handle = (set(self.driver.window_handles) - known).pop()
        self.driver.switch_to.window(new_handle)
        return original, new_handle

    def heading(self):
        return self.text_of(self.HEADING)


class IframePage(InternetPage):
    PATH = "/iframe"
    FRAME = (By.ID, "mce_0_ifr")
    BODY = (By.ID, "tinymce")

    def editor_text(self):
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(self.FRAME), "the editor iFrame is missing")
        try:
            return self.text_of(self.BODY)
        finally:
            self.driver.switch_to.default_content()


class DropdownPage(InternetPage):
    PATH = "/dropdown"
    SELECT = (By.ID, "dropdown")

    def choose(self, visible_text):
        Select(self.find(self.SELECT)).select_by_visible_text(visible_text)

    def selected(self):
        return Select(self.find(self.SELECT)).first_selected_option.text


class CheckboxesPage(InternetPage):
    PATH = "/checkboxes"
    BOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")

    def states(self):
        self.find(self.BOXES)
        return [box.is_selected() for box in self.find_all(self.BOXES)]

    def set_state(self, index, wanted):
        box = self.find_all(self.BOXES)[index]
        if box.is_selected() != wanted:
            box.click()


class DynamicLoadingPage(InternetPage):
    PATH = "/dynamic_loading/1"
    START = (By.CSS_SELECTOR, "#start button")
    FINISH = (By.CSS_SELECTOR, "#finish h4")

    def start_and_read(self):
        self.click(self.START)
        return self.text_of(self.FINISH)              # text_of() waits for visibility, not just presence
