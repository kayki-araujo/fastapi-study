from typing import Optional

from pydantic import BaseModel, Field

from app.issue import IssuePriority, IssueStatus


class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=1000)
    priority: IssuePriority = IssuePriority.medium


class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(default=None, max_length=1000)
    priority: Optional[IssuePriority] = None
    status: Optional[IssueStatus] = None


class Issue(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus = IssueStatus.open
