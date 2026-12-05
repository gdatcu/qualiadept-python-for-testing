# Starter code – Challenge 1
def css_attr(tag, **attrs):
    """Builds a CSS selector of the form tag[attribute='value'][...]."""
    pass

# Verification tests:
# # Verification tests – Challenge 1
# assert css_attr("input", name="username") == "input[name='username']"
# assert css_attr("button", type="submit") == "button[type='submit']"
# assert css_attr("button", data_testid="login-submit") == "button[data-testid='login-submit']"
# assert css_attr("input", placeholder="Type for hints...") == "input[placeholder='Type for hints...']"
# assert css_attr("input", type="password", name="password") == "input[type='password'][name='password']"
# assert css_attr("a", title="O'Brien") == "a[title='O\\'Brien']"
# assert css_attr("div") == "div"
# print("Challenge 1: all tests passed")   # → Challenge 1: all tests passed
