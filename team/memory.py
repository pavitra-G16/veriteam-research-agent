class TeamMemory:
    def __init__(self):
        self.storage = []

    def add_entry(self, role, content):
        self.storage.append({"role": role, "content": content})

    def get_history(self):
        return list(self.storage)

    def clear(self):
        self.storage.clear()
