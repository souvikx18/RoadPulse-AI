"""Repository for Complaint records."""

from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.complaint import Complaint
from app.models.enums import ComplaintStatus
from app.repositories.base import BaseRepository


class ComplaintRepository(BaseRepository[Complaint]):
    """Data access helpers for municipal complaints."""

    def __init__(self, db: Session) -> None:
        super().__init__(db, Complaint)

    def list_by_status(
        self,
        status: ComplaintStatus,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Complaint]:
        """List complaints filtered by workflow status."""
        stmt = (
            select(Complaint)
            .where(Complaint.status == status)
            .order_by(Complaint.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()

    def list_by_inspection(
        self,
        inspection_id: int,
        *,
        offset: int = 0,
        limit: int = 100,
    ) -> Sequence[Complaint]:
        """List complaints generated from a given inspection."""
        stmt = (
            select(Complaint)
            .where(Complaint.inspection_id == inspection_id)
            .order_by(Complaint.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return self.db.scalars(stmt).all()
