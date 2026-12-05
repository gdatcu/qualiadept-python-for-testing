"""Session 2 – collection checks: filtering, synchronisation, UI vs. API, per-endpoint report."""
from collections import Counter
from collections import defaultdict

def filter_high_value_orders(orders: list, min_total: float) -> list:
    return sorted(
        o["order_id"]
        for o in orders
        if o["status"] == "completed" and o["total"] >= min_total
    )


def find_user_discrepancies(primary_users: list, secondary_users: list) -> dict:
    missing = sorted(set(primary_users) - set(secondary_users))
    duplicates = sorted(user for user, n in Counter(secondary_users).items() if n > 1)
    return {"missing_in_secondary": missing, "duplicates_in_secondary": duplicates}


def compare_table_with_api(ui_rows: list, api_items: list) -> dict:
    fields = ("client", "status")
    ui = {int(id_.strip()): {"client": client.strip(), "status": status.strip()}
          for id_, client, status in ui_rows}
    api = {item["id"]: {f: item[f] for f in fields} for item in api_items}

    mismatched = [
        {"id": id_, "field": f, "ui": ui[id_][f], "api": api[id_][f]}
        for id_ in sorted(ui.keys() & api.keys())
        for f in sorted(fields)
        if ui[id_][f] != api[id_][f]
    ]
    return {
        "missing_in_ui": sorted(api.keys() - ui.keys()),
        "extra_in_ui": sorted(ui.keys() - api.keys()),
        "mismatched": mismatched,
    }


def summarize_requests(entries: list, sla_ms: int) -> dict:
    groups = defaultdict(list)
    for e in entries:
        groups[e["endpoint"]].append(e)

    report = {}
    for endpoint in sorted(groups):
        group = groups[endpoint]
        report[endpoint] = {
            "count": len(group),
            "errors": sum(1 for e in group if e["status"] >= 500),
            "max_ms": max(e["ms"] for e in group),
            "sla_breaches": sum(1 for e in group if e["ms"] > sla_ms),
        }
    return report
