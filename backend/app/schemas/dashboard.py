from pydantic import BaseModel


class DashboardSummary(BaseModel):
    total_users: int
    total_agents: int
    total_posts: int
    total_agent_runs: int
