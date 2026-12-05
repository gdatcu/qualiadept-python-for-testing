"""The API data models: serialisation (Python → JSON) and deserialisation (JSON → Python)."""
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class OrderRequest:
    book_id: int
    customer_name: str

    def to_json(self) -> dict:
        """The Python field names (snake_case) become the API ones (camelCase)."""
        return {"bookId": self.book_id, "customerName": self.customer_name}


@dataclass(frozen=True)
class Order:
    id: str
    book_id: int
    customer_name: str
    quantity: int
    created_at: datetime

    @classmethod
    def from_json(cls, data: dict) -> "Order":
        return cls(
            id=data["id"],
            book_id=int(data["bookId"]),
            customer_name=data["customerName"],
            quantity=data["quantity"],
            created_at=datetime.fromtimestamp(data["timestamp"] / 1000, tz=timezone.utc),
        )
