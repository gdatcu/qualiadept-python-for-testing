"""Session 9 – the offline examples from Chapter 8 (run and verified). Run with: python examples/ch08_dropdowns_checkboxes.py"""

# -------------------- Example 1 --------------------
class FakeCheckbox:
    def __init__(self, checked):
        self.checked, self.clicks = checked, 0

    def is_selected(self):
        return self.checked

    def click(self):
        self.checked, self.clicks = not self.checked, self.clicks + 1


def set_checkbox(element, wanted):
    """Brings the checkbox into the wanted state. Clicks only if needed."""
    if element.is_selected() != wanted:
        element.click()
    return element.is_selected()


boxes = [FakeCheckbox(False), FakeCheckbox(True)]          # as on /checkboxes: the second one is ticked
print([set_checkbox(b, True) for b in boxes], [b.clicks for b in boxes])
print([set_checkbox(b, True) for b in boxes], [b.clicks for b in boxes])
# → [True, True] [1, 0]
# → [True, True] [1, 0]
