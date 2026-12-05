import re

REPORT = []
_STACK = []
_PLACEHOLDER = re.compile(r"\{(\w+)\}")


def step(title):
    def decorator(func):
        def wrapper(*args, **kwargs):
            name = _PLACEHOLDER.sub(lambda m: str(kwargs.get(m.group(1), m.group(0))), title)
            node = {"title": name, "status": "passed", "children": []}
            (_STACK[-1]["children"] if _STACK else REPORT).append(node)
            _STACK.append(node)
            try:
                return func(*args, **kwargs)
            except Exception:
                node["status"] = "failed"
                raise
            finally:
                _STACK.pop()
        return wrapper
    return decorator
