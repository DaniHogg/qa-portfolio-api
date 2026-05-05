from __future__ import annotations

from copy import deepcopy

# Seeded in-memory records intentionally mirror jsonplaceholder-style fields used by tests.
INITIAL_USERS = [
    {
        "id": 1,
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "leanne@example.com",
        "address": {
            "street": "Kulas Light",
            "suite": "Apt. 556",
            "city": "Gwenborough",
            "zipcode": "92998-3874",
            "geo": {"lat": "-37.3159", "lng": "81.1496"},
        },
        "phone": "1-770-736-8031 x56442",
        "website": "hildegard.org",
        "company": {
            "name": "Romaguera-Crona",
            "catchPhrase": "Multi-layered client-server neural-net",
            "bs": "harness real-time e-markets",
        },
    },
    {
        "id": 2,
        "name": "Ervin Howell",
        "username": "Antonette",
        "email": "ervin@example.com",
        "address": {
            "street": "Victor Plains",
            "suite": "Suite 879",
            "city": "Wisokyburgh",
            "zipcode": "90566-7771",
            "geo": {"lat": "-43.9509", "lng": "-34.4618"},
        },
        "phone": "010-692-6593 x09125",
        "website": "anastasia.net",
        "company": {
            "name": "Deckow-Crist",
            "catchPhrase": "Proactive didactic contingency",
            "bs": "synergize scalable supply-chains",
        },
    },
]

INITIAL_POSTS = [
    {"id": 1, "userId": 1, "title": "post one", "body": "first post body"},
    {"id": 2, "userId": 1, "title": "post two", "body": "second post body"},
    {"id": 3, "userId": 2, "title": "post three", "body": "third post body"},
]

INITIAL_TODOS = [
    {"id": 1, "userId": 1, "title": "todo one", "completed": True},
    {"id": 2, "userId": 1, "title": "todo two", "completed": False},
    {"id": 3, "userId": 2, "title": "todo three", "completed": True},
]

INITIAL_ALBUMS = [
    {"id": 1, "userId": 1, "title": "album one"},
    {"id": 2, "userId": 1, "title": "album two"},
    {"id": 3, "userId": 2, "title": "album three"},
]

INITIAL_COMMENTS = [
    {
        "id": 1,
        "postId": 1,
        "name": "comment one",
        "email": "commenter1@example.com",
        "body": "Nice post",
    },
    {
        "id": 2,
        "postId": 1,
        "name": "comment two",
        "email": "commenter2@example.com",
        "body": "Helpful details",
    },
    {
        "id": 3,
        "postId": 3,
        "name": "comment three",
        "email": "commenter3@example.com",
        "body": "Thanks for sharing",
    },
]


class InMemoryStore:
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.users = deepcopy(INITIAL_USERS)
        self.posts = deepcopy(INITIAL_POSTS)
        self.todos = deepcopy(INITIAL_TODOS)
        self.albums = deepcopy(INITIAL_ALBUMS)
        self.comments = deepcopy(INITIAL_COMMENTS)

    def next_post_id(self) -> int:
        return max((item["id"] for item in self.posts), default=0) + 1


store = InMemoryStore()
