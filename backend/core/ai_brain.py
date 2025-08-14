# core/ai_brain.py
import json
import os

MEMORY_FILE = "database/memory.json"

class MemorySystem:
    def __init__(self):
        self.short_term = []
        self.long_term = self.load_memory()

    def load_memory(self):
        if os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def save_memory(self):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.long_term, f, indent=4)

    def remember(self, user_input, ai_response):
        # Short-term store
        self.short_term.append({"user": user_input, "ai": ai_response})
        if len(self.short_term) > 10:  # 10 last messages only
            self.short_term.pop(0)

    def remember_fact(self, key, value):
        self.long_term[key] = value
        self.save_memory()

    def recall_fact(self, key):
        return self.long_term.get(key)

    def get_conversation_context(self):
        return self.short_term

# Example AI logic
def generate_response(user_input, memory: MemorySystem):
    # Check if it's a fact recall
    if "mera naam kya hai" in user_input.lower():
        name = memory.recall_fact("name")
        if name:
            return f"Tumhara naam {name} hai."
        else:
            return "Mujhe abhi tumhara naam yaad nahi, kya tum bataoge?"

    if "mera naam" in user_input.lower():
        # Extract name
        parts = user_input.split()
        if len(parts) >= 3:
            name = parts[-1]
            memory.remember_fact("name", name)
            return f"Thik hai, mujhe yaad rahega ki tumhara naam {name} hai."
        return "Mujhe samajh nahi aaya, tum apna naam dobara batao."

    # Otherwise generic conversation
    return f"Mujhe samajh aaya: '{user_input}'. Tum aur batao."

