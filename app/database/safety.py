BLOCKED_KEYWORDS = ["DROP", "DELETE", "INSERT", "UPDATE", "ALTER", "TRUNCATE", "CREATE"]

from typing import Optional

def safety_error(query: str) -> Optional[str]:
    q = query.strip()
    if not q.upper().startswith("SELECT"):
        return "ERROR: Only SELECT queries are permitted."
    upper_q = q.upper()
    for kw in BLOCKED_KEYWORDS:
        if kw in upper_q:
            return f"ERROR: Keyword '{kw}' is not allowed."
    return None