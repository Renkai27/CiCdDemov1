"""Tiny demo API: user search + a simple report.

Mirrors the kind of features found in an admin app (user management
search and reporting) so the project is easy to talk about.
"""
from collections import Counter
from typing import Optional

from fastapi import FastAPI

app = FastAPI(title="CI/CD Demo API")

# In-memory data keeps the demo simple. A real app would query SQL Server.
USERS = [
    {"id": 1, "name": "Alice Nguyen", "role": "admin", "active": True},
    {"id": 2, "name": "Bob Martinez", "role": "editor", "active": True},
    {"id": 3, "name": "Carla Singh", "role": "viewer", "active": False},
    {"id": 4, "name": "Dan Okafor", "role": "editor", "active": True},
    {"id": 5, "name": "Erin Walsh", "role": "viewer", "active": True},
]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/users/search")
def search_users(
    q: Optional[str] = None,
    role: Optional[str] = None,
    active: Optional[bool] = None,
):
    """Filter users by name text, role and active status."""
    results = USERS
    if q:
        results = [u for u in results if q.lower() in u["name"].lower()]
    if role:
        results = [u for u in results if u["role"] == role]
    if active is not None:
        results = [u for u in results if u["active"] == active]
    return {"count": len(results), "users": results}


@app.get("/reports/users-by-role")
def users_by_role():
    """Simple report: number of users per role, plus active total."""
    counts = Counter(u["role"] for u in USERS)
    return {
        "by_role": dict(counts),
        "total": len(USERS),
        "active": sum(1 for u in USERS if u["active"]),
    }
