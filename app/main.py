from __future__ import annotations

import os
from copy import deepcopy
from typing import Any

from fastapi import FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware

from app.data import store

app = FastAPI(title="QA Portfolio API", version="0.1.0")


def _cors_origins_from_env() -> list[str]:
    raw_value = os.getenv("CORS_ALLOW_ORIGINS", "")
    return [origin.strip() for origin in raw_value.split(",") if origin.strip()]


allowed_origins = _cors_origins_from_env()
if allowed_origins:
    # Keep CORS opt-in so API-only test usage has no browser-specific overhead.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/admin/reset", status_code=204)
def reset_data() -> Response:
    # Helpful for deterministic local test reruns.
    store.reset()
    return Response(status_code=204)


@app.get("/users")
def get_users() -> list[dict[str, Any]]:
    return store.users


@app.get("/users/{user_id}")
def get_user(user_id: int) -> dict[str, Any]:
    for user in store.users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.get("/posts")
def get_posts(userId: int | None = Query(default=None)) -> list[dict[str, Any]]:
    if userId is None:
        return store.posts
    return [post for post in store.posts if post["userId"] == userId]


@app.get("/posts/{post_id}")
def get_post(post_id: int) -> dict[str, Any]:
    for post in store.posts:
        if post["id"] == post_id:
            return post
    raise HTTPException(status_code=404, detail="Post not found")


@app.get("/posts/{post_id}/comments")
def get_post_comments(post_id: int) -> list[dict[str, Any]]:
    return [comment for comment in store.comments if comment["postId"] == post_id]


@app.post("/posts", status_code=201)
def create_post(payload: dict[str, Any]) -> dict[str, Any]:
    created = {
        "id": store.next_post_id(),
        "userId": int(payload.get("userId", 1)),
        "title": str(payload.get("title", "")),
        "body": str(payload.get("body", "")),
    }
    store.posts.append(created)
    return created


@app.put("/posts/{post_id}")
def update_post(post_id: int, payload: dict[str, Any]) -> dict[str, Any]:
    for index, post in enumerate(store.posts):
        if post["id"] == post_id:
            updated = {
                "id": post_id,
                "userId": int(payload.get("userId", post["userId"])),
                "title": str(payload.get("title", post["title"])),
                "body": str(payload.get("body", post["body"])),
            }
            store.posts[index] = updated
            return updated
    raise HTTPException(status_code=404, detail="Post not found")


@app.patch("/posts/{post_id}")
def patch_post(post_id: int, payload: dict[str, Any]) -> dict[str, Any]:
    for post in store.posts:
        if post["id"] == post_id:
            patched = deepcopy(post)
            if "userId" in payload:
                patched["userId"] = int(payload["userId"])
            if "title" in payload:
                patched["title"] = str(payload["title"])
            if "body" in payload:
                patched["body"] = str(payload["body"])
            post.update(patched)
            return post
    raise HTTPException(status_code=404, detail="Post not found")


@app.delete("/posts/{post_id}")
def delete_post(post_id: int) -> dict[str, Any]:
    for index, post in enumerate(store.posts):
        if post["id"] == post_id:
            del store.posts[index]
            return {}
    raise HTTPException(status_code=404, detail="Post not found")


@app.get("/todos")
def get_todos(completed: str | None = Query(default=None)) -> list[dict[str, Any]]:
    if completed is None:
        return store.todos
    completed_bool = completed.lower() == "true"
    return [todo for todo in store.todos if todo["completed"] is completed_bool]


@app.get("/albums")
def get_albums(userId: int | None = Query(default=None)) -> list[dict[str, Any]]:
    if userId is None:
        return store.albums
    return [album for album in store.albums if album["userId"] == userId]
