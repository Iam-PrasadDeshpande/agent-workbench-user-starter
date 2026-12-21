"""A mock connector. It returns fixed sample incidents so you can run and test the agent with no account.

To read your own system, replace `search_incidents` with a read-only call to it. Keep the same return shape,
read the secret from an environment variable (never from code) and keep the call read-only.
"""

SAMPLE = [
    {"number": "INC0010001", "short_description": "VPN drops every hour", "priority": "3"},
    {"number": "INC0010002", "short_description": "Printer queue stuck", "priority": "4"},
]


def search_incidents(query: str, limit: int = 5) -> list[dict]:
    q = (query or "").lower()
    return [i for i in SAMPLE if q in i["short_description"].lower()][: max(1, min(limit, 20))]
