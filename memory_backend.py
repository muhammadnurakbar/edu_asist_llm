# memory_backend.py
class ConversationMemory:
    def __init__(self, use_redis=False):
        self.use_redis = use_redis
        self.storage = {}  # simple dict: session_id -> concat messages

    def add_message(self, session_id, role, text):
        if session_id not in self.storage:
            self.storage[session_id] = []
        self.storage[session_id].append(f"{role}: {text}")
        # optional: trim to last N messages
        self.storage[session_id] = self.storage[session_id][-10:]

    def get_recent(self, session_id):
        if session_id in self.storage:
            return "\n".join(self.storage[session_id])
        return ""