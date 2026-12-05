# Starter code – Challenge 2
def xpath_literal(text):
    """Turns any text into a valid XPath 1.0 literal."""
    pass


def button_by_text(text):
    """XPath for the button with the given visible text."""
    pass

# Verification tests:
# # Verification tests – Challenge 2
# assert xpath_literal("Admin") == "'Admin'"
# assert xpath_literal("O'Brien") == '"O\'Brien"'
# assert xpath_literal('He said "it\'s ok"') == 'concat(\'He said "it\', "\'", \'s ok"\')'
# assert button_by_text("Search") == "//button[normalize-space()='Search']"
# assert button_by_text("Don't save") == '//button[normalize-space()="Don\'t save"]'
# print("Challenge 2: all tests passed")   # → Challenge 2: all tests passed
