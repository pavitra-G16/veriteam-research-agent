from .planner import PlannerAgent
from .checker import FactCheckerAgent
from .memory import TeamMemory
from .budget import BudgetTracker
from .tools import ResearchTools

class ResearchTeam:
    def __init__(self):
        self.planner = PlannerAgent()
        self.checker = FactCheckerAgent()
        self.memory = TeamMemory()
        self.budget = BudgetTracker()
        self.tools = ResearchTools()

    def run_research(self, topic):
        plan = self.planner.create_plan(topic)
        self.memory.add_entry("planner", plan)
        
        search_res = self.tools.search_web(topic)
        self.memory.add_entry("researcher", search_res)
        
        claims = [f"Found relevant information on {topic}"]
        verification = self.checker.check_claims(claims)
        self.memory.add_entry("checker", verification)
        
        self.budget.consume(250)
        
        return {
            "topic": topic,
            "plan": plan,
            "verification": verification,
            "summary": self.tools.summarize(search_res),
            "budget": self.budget.get_summary()
        }

    def get_status(self):
        return {
            "status": "ready",
            "memory_entries": len(self.memory.get_history()),
            "budget": self.budget.get_summary()
        }
