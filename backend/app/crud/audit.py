from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models.audit_log import AuditLog


def create_audit_log(db: Session, actor_id: int | None, action: str, target_type: str | None = None, target_id: int | None = None, detail: str | None = None) -> AuditLog:
    log = AuditLog(actor_id=actor_id, action=action, target_type=target_type, target_id=target_id, detail=detail)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def list_audit_logs(db: Session, page: int = 1, size: int = 20, q: Optional[str] = None, target_type: Optional[str] = None) -> Tuple[List[AuditLog], int]:
    query = db.query(AuditLog)
    if q:
        query = query.filter(AuditLog.detail.ilike(f"%{q}%") | AuditLog.action.ilike(f"%{q}%"))
    if target_type:
        query = query.filter(AuditLog.target_type == target_type)
    total = query.count()
    items = query.order_by(desc(AuditLog.created_at)).offset((page - 1) * size).limit(size).all()
    return items, total
