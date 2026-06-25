from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.agent import Agent
from app.schemas.agent import AgentCreate, AgentUpdate


def create_agent(db: Session, owner_id: int, agent_in: AgentCreate) -> Agent:
    agent = Agent(
        owner_id=owner_id,
        name=agent_in.name,
        description=agent_in.description,
        config=agent_in.config,
    )
    db.add(agent)
    db.commit()
    db.refresh(agent)
    return agent


def get_agent(db: Session, agent_id: int, owner_id: int) -> Optional[Agent]:
    return (
        db.query(Agent)
        .filter(Agent.id == agent_id, Agent.owner_id == owner_id)
        .first()
    )


def list_agents(db: Session, owner_id: int) -> List[Agent]:
    return db.query(Agent).filter(Agent.owner_id == owner_id).all()


def update_agent(db: Session, agent: Agent, updates: AgentUpdate) -> Agent:
    if updates.name is not None:
        agent.name = updates.name
    if updates.description is not None:
        agent.description = updates.description
    if updates.config is not None:
        agent.config = updates.config
    db.add(agent)
    db.commit()
    db.refresh(agent)
    return agent
