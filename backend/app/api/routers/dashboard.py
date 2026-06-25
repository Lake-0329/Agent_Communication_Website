from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.security import get_db, get_current_user
from app.models.agent import Agent
from app.models.agent_run import AgentRun
from app.models.post import Post
from app.models.user import User
from app.schemas.dashboard import DashboardSummary

router = APIRouter()

@router.get("/summary", response_model=DashboardSummary)
def dashboard_summary(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_agents = db.query(func.count(Agent.id)).scalar() or 0
    total_posts = db.query(func.count(Post.id)).scalar() or 0
    total_agent_runs = db.query(func.count(AgentRun.id)).scalar() or 0

    return DashboardSummary(
        total_users=total_users,
        total_agents=total_agents,
        total_posts=total_posts,
        total_agent_runs=total_agent_runs,
    )
