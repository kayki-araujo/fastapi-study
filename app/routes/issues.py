import uuid

from fastapi import APIRouter, HTTPException, status

from app.issue import IssueStatus
from app.schemas import Issue, IssueCreate, IssueUpdate
from app.storage import load_data, save_data

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])


@router.get("/", response_model=list[Issue])
async def get_issues() -> list[Issue]:
    """retrieve all issues."""
    issues = load_data()
    return issues


@router.post("/", response_model=Issue, status_code=status.HTTP_201_CREATED)
async def create_issue(payload: IssueCreate) -> Issue:
    """Create a new issue."""
    issues = load_data()
    new_issue = Issue(
        id=str(uuid.uuid4()),
        title=payload.title,
        description=payload.description,
        priority=payload.priority,
        status=IssueStatus.open,
    )
    issues.append(new_issue)
    save_data(issues)
    return new_issue


@router.get(
    "/{issue_id}",
    response_model=Issue,
    responses={404: {"description": "Issue not found"}},
)
async def get_issue(issue_id: str) -> Issue:
    """Retrieve a single issue by ID."""
    issues = load_data()
    for issue in issues:
        if issue.id == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")


@router.put(
    "/{issue_id}",
    response_model=Issue,
    responses={404: {"description": "Issue not found"}},
)
async def update_issue(issue_id: str, payload: IssueUpdate):
    """Update an existing issue"""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue.id == issue_id:
            updated_issue = issue.model_copy()
            if payload.title is not None:
                updated_issue.title = payload.title
            if payload.description is not None:
                updated_issue.description = payload.description
            if payload.priority is not None:
                updated_issue.priority = payload.priority
            if payload.status is not None:
                updated_issue.status = payload.status
            issues[index] = updated_issue
            save_data(issues)
            return updated_issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")


@router.delete(
    "/{issue_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Issue not found"}},
)
async def delete_issue(issue_id: str):
    """Delete an issue by ID."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue.id == issue_id:
            issues.pop(index)
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")
