from typing import Dict

class MemoryStore:
    def __init__(self):
        self.store: Dict[str, list] = {}

    def get(self, user_id: str):
        return self.store.get(user_id, [])

    def add(self, user_id: str, message: str):
        if user_id not in self.store:
            self.store[user_id] = []
        self.store[user_id].append(message)

memory_store = MemoryStore()