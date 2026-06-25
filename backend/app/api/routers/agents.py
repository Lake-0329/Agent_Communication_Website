from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import get_current_user, get_db
from app.crud.agent import create_agent, get_agent, list_agents, update_agent
from app.schemas.agent import AgentCreate, AgentOut, AgentRunCreate, AgentRunOut, AgentUpdate
from app.services.agent_runner import run_agent

router = APIRouter()

@router.get("/", response_model=list[AgentOut])
def read_agents(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return list_agents(db, current_user.id)

@router.post("/", response_model=AgentOut)
def create_new_agent(agent_in: AgentCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return create_agent(db, current_user.id, agent_in)

@router.get("/{agent_id}", response_model=AgentOut)
def get_agent_by_id(agent_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    agent = get_agent(db, agent_id, current_user.id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent

@router.put("/{agent_id}", response_model=AgentOut)
def update_existing_agent(agent_id: int, updates: AgentUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    agent = get_agent(db, agent_id, current_user.id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return update_agent(db, agent, updates)

@router.post("/{agent_id}/run", response_model=AgentRunOut)
def run_agent_route(agent_id: int, run_in: AgentRunCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    agent = get_agent(db, agent_id, current_user.id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    run = run_agent(db, agent, run_in.prompt)
    return run
