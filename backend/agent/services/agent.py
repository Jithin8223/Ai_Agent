from .router import AgentRouter
from .planner import Planner
from .executor import Executor


class Agent:

    def __init__(self):

        self.router = AgentRouter()

        self.planner = Planner()

        self.executor = Executor()

    def run(self, message):

        route = self.router.route(message)

        plan = self.planner.plan(route)

        result = self.executor.execute(
            plan["tool"],
            message,
        )

        return result