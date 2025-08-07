import json, os
from datetime import datetime
from typing import Dict
from models.user import User

class MemoryStorage:
    def __init__(self, path='storage.json', stats_path='storage_stats.json'):
        self.users: Dict[int, User] = {}
        self.path = path
        self.stats_path = stats_path
        self.load()

    def get_user(self, user_id: int) -> User:
        if user_id not in self.users:
            self.users[user_id] = User(id=user_id, context=[])
        return self.users[user_id]

    def get_user_start(self, user_id: int) -> User:
        self.users[user_id] = User(id=user_id, context=[])
        return self.users[user_id]

    def update_request(self, user: User):
        user.last_request = datetime.now()
        user.request_count += 1

    def update_capacity(self, user: User):
        user.context_capacity += len(user.context[-1]['text'])

    def reset_counts(self):
        for u in self.users.values():
            u.request_count = 0
            u.context_capacity = 0

    def save(self):
        dump = {
            uid: {
                "id": u.id,
                "role": u.role,
                "last_request": u.last_request.isoformat() if u.last_request else None,
                "request_count": u.request_count,
                "context_capacity": u.context_capacity,
                "context": u.context,
            } for uid, u in self.users.items()
        }
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(dump, f, ensure_ascii=False, indent=2)

    def load(self):
        if not os.path.exists(self.path):
            return
        with open(self.path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for uid, u in data.items():
            self.users[int(uid)] = User(
                id=u["id"],
                role=u["role"],
                last_request=datetime.fromisoformat(u["last_request"]) if u["last_request"] else None,
                request_count=u["request_count"],
                context_capacity=u["context_capacity"],
                context=u["context"] or []
            )
