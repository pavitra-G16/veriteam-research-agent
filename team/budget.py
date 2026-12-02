class BudgetTracker:
    def __init__(self, max_tokens=100000, max_steps=50):
        self.max_tokens = max_tokens
        self.max_steps = max_steps
        self.used_tokens = 0
        self.current_steps = 0

    def consume(self, tokens=100):
        self.used_tokens += tokens
        self.current_steps += 1
        return self.has_budget()

    def has_budget(self):
        return self.used_tokens < self.max_tokens and self.current_steps < self.max_steps

    def get_summary(self):
        return {
            "used_tokens": self.used_tokens,
            "max_tokens": self.max_tokens,
            "current_steps": self.current_steps,
            "max_steps": self.max_steps
        }
