def css_attr(tag, **attrs):
    parts = [tag]
    for name, value in attrs.items():
        name = name.replace("_", "-")
        value = str(value).replace("\\", "\\\\").replace("'", "\\'")
        parts.append(f"[{name}='{value}']")
    return "".join(parts)
