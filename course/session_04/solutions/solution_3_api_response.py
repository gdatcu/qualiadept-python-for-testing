

class ApiResponse:
    def __init__(self, status_code: int, body: dict | None = None, elapsed_ms: float = 0.0):
        self.status_code = status_code
        self.body = body if body is not None else {}
        self.elapsed_ms = elapsed_ms

    @classmethod
    def from_dict(cls, raw: dict) -> "ApiResponse":
        return cls(raw["status"], raw.get("json"), raw.get("time_ms", 0.0))

    @property
    def is_success(self) -> bool:
        return 200 <= self.status_code < 300

    def get(self, path: str, default=None):
        value = self.body
        try:
            for key in path.split("."):
                value = value[int(key)] if isinstance(value, list) else value[key]
        except (KeyError, IndexError, ValueError, TypeError):
            return default
        return value

    def __eq__(self, other):
        if not isinstance(other, ApiResponse):
            return NotImplemented
        return (self.status_code, self.body) == (other.status_code, other.body)

    def __repr__(self) -> str:
        return f"ApiResponse(status={self.status_code}, keys={sorted(self.body)})"
