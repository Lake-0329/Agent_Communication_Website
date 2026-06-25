from sqlalchemy.orm import Session

from app.models.agent_run import AgentRun
from app.services.ai_client import OpenAIClient


def run_agent(db: Session, agent, prompt: str) -> AgentRun:
    system_prompt = f"""You are a digital assistant named {agent.name}.
{agent.description or 'You help users with tasks like weather query, schedule planning, and social guidance.'}"""

    client = OpenAIClient()
    response = client.chat_completion(prompt, system_prompt=system_prompt)

    run_record = AgentRun(
        agent_id=agent.id,
        user_input=prompt,
        response_text=response,
    )
    db.add(run_record)
    db.commit()
    db.refresh(run_record)
    return run_record
