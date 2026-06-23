from fastapi import APIRouter

from app.api.v1.endpoints import ai, auth, emails, knowledge, mailboxes, monitoring, runs, sop_candidates, sops, tickets, users

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(mailboxes.router, prefix="/mailboxes", tags=["mailboxes"])
api_router.include_router(emails.router, prefix="/emails", tags=["emails"])
api_router.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
api_router.include_router(sops.router, prefix="/sops", tags=["sops"])
api_router.include_router(sop_candidates.router, prefix="/sop-candidates", tags=["sop-candidates"])
api_router.include_router(knowledge.router, prefix="/knowledge", tags=["knowledge"])
api_router.include_router(ai.router, prefix="/ai", tags=["ai"])
api_router.include_router(monitoring.router, prefix="/monitoring", tags=["monitoring"])
api_router.include_router(runs.router, prefix="/runs", tags=["runs"])
