"""In-process functional workspace used by the local development console.

The repository layer can replace this service without changing the HTTP contract.
Keeping the state here makes the complete review workflow runnable before Postgres,
mail credentials and workers are configured.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from threading import Lock
from uuid import uuid4

from fastapi import HTTPException

from app.schemas.run import Run
from app.schemas.sop import Sop, SopWrite
from app.schemas.sop_candidate import SopCandidate
from app.schemas.ticket import Ticket, TicketAction, TicketDetail, TicketUpdate
from app.services.mock_data import DETAILS, SOPS, SOP_CANDIDATES, TICKETS


CATEGORIES = [
    {"key": "uncategorized", "label": "未分类", "color": "#94a3b8", "hasSop": False},
    {"key": "shipping", "label": "实际-订单物流", "color": "#2563eb", "hasSop": True},
    {"key": "after_sales", "label": "实际-售后退换", "color": "#dc2626", "hasSop": True},
    {"key": "billing", "label": "账单与支付", "color": "#7c3aed", "hasSop": True},
    {"key": "product_feedback", "label": "产品反馈", "color": "#059669", "hasSop": True},
    {"key": "reputation", "label": "口碑评价队列", "color": "#d97706", "hasSop": True},
]


class WorkspaceService:
    CATEGORIES = CATEGORIES
    def __init__(self) -> None:
        self._lock = Lock()
        self.tickets = {item.id: deepcopy(item) for item in TICKETS}
        self.details = {key: deepcopy(value) for key, value in DETAILS.items()}
        self.sops = {item.id: deepcopy(item) for item in SOPS}
        self.candidates = {item.id: deepcopy(item) for item in SOP_CANDIDATES}
        self.runs: list[Run] = [
            Run(
                id="run-73", status="success", stage="finalize", triggered_by="manual",
                triggered_by_user="admin@wonderbiotics.com", started_at="2026-06-17 09:10",
                finished_at="2026-06-17 09:14", candidates_count=24, processed_count=24,
                skipped_count=7, drafts_created=17,
            )
        ]
        self._seed_current_fields()

    def _seed_current_fields(self) -> None:
        seeds = {
            "ticket-1": ("shipping", "实际-订单物流", "pending_review", "delivery_issue"),
            "ticket-2": ("billing", "账单与支付", "pending_review", "llm_fallback"),
            "ticket-3": ("after_sales", "实际-售后退换", "approved_send_failed", "rebill_dispute"),
        }
        for ticket_id, (category, label, status, source) in seeds.items():
            ticket = self.tickets[ticket_id]
            detail = self.details[ticket_id]
            values = {
                "category": category, "category_label": label, "status": status,
                "match_source": source, "draft_subject": f"Re: {ticket.subject}",
                "original_email": detail.messages[0].content if detail.messages else "",
                "original_email_cn": detail.ai_summary,
                "order_snapshot": "Shopify: order linked · Payment: verified\nGoodcang: tracking pending refresh",
                "reply_cn": "已按当前 SOP 生成英文回复，发送前请复核金额、物流与承诺时间。",
            }
            self.tickets[ticket_id] = ticket.model_copy(update=values)
            self.details[ticket_id] = detail.model_copy(update=values)

    def list_tickets(self, status: str | None = None, keyword: str | None = None) -> list[Ticket]:
        rows = list(self.tickets.values())
        if status:
            rows = [row for row in rows if row.status == status]
        if keyword:
            key = keyword.casefold()
            rows = [row for row in rows if key in f"{row.subject} {row.customer_email} {row.intent}".casefold()]
        return sorted(rows, key=lambda row: row.updated_at, reverse=True)

    def get_ticket(self, ticket_id: str) -> TicketDetail:
        if ticket_id not in self.details:
            raise HTTPException(404, "Ticket not found")
        return self.details[ticket_id]

    def update_ticket(self, ticket_id: str, payload: TicketUpdate) -> TicketDetail:
        with self._lock:
            detail = self.get_ticket(ticket_id)
            changes = payload.model_dump(exclude_none=True)
            changes["updated_at"] = self._now()
            updated = detail.model_copy(update=changes)
            self.details[ticket_id] = updated
            self.tickets[ticket_id] = Ticket(**updated.model_dump())
            return updated

    def act(self, ticket_id: str, action: str, payload: TicketAction) -> TicketDetail:
        transitions = {
            "approve": "approved",
            "reject": "rejected",
            "skip": "skipped",
            "schedule": "scheduled_send",
            "send": "sent",
            "retry": "approved",
        }
        if action not in transitions:
            raise HTTPException(400, "Unknown action")
        detail = self.get_ticket(ticket_id)
        if action in {"send", "schedule"} and not detail.draft.strip():
            raise HTTPException(409, "Empty draft cannot be sent")
        changes = {
            "status": transitions[action],
            "reviewer_email": payload.reviewer_email or detail.reviewer_email,
            "updated_at": self._now(),
            "send_error": "" if action in {"retry", "send"} else detail.send_error,
        }
        if action == "schedule":
            changes["scheduled_send_at"] = payload.scheduled_send_at or self._now()
        updated = detail.model_copy(update=changes)
        self.details[ticket_id] = updated
        self.tickets[ticket_id] = Ticket(**updated.model_dump())
        return updated

    def trigger_run(self, user: str, max_emails: int) -> Run:
        now = self._now()
        run = Run(
            id=f"run-{uuid4().hex[:8]}", status="success", stage="finalize",
            triggered_by="manual", triggered_by_user=user, started_at=now, finished_at=now,
            candidates_count=min(max_emails, len(self.tickets)), processed_count=len(self.tickets),
            drafts_created=sum(1 for item in self.tickets.values() if item.status == "pending_review"),
        )
        self.runs.insert(0, run)
        return run

    def create_sop(self, payload: SopWrite) -> Sop:
        row = Sop(id=f"sop-{uuid4().hex[:8]}", hit_rate=0, updated_at=self._today(), **payload.model_dump())
        self.sops[row.id] = row
        return row

    def update_sop(self, sop_id: str, payload: SopWrite) -> Sop:
        current = self.sops.get(sop_id)
        if not current:
            raise HTTPException(404, "SOP not found")
        row = current.model_copy(update={**payload.model_dump(), "updated_at": self._today()})
        self.sops[sop_id] = row
        return row

    def promote_candidate(self, candidate_id: str) -> Sop:
        candidate = self.candidates.get(candidate_id)
        if not candidate:
            raise HTTPException(404, "Candidate not found")
        self.candidates[candidate_id] = candidate.model_copy(update={"status": "promoted"})
        return self.create_sop(SopWrite(
            name=candidate.title, category=candidate.category, status="draft",
            triggers=[], content=candidate.reason,
        ))

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")

    @staticmethod
    def _today() -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d")


workspace = WorkspaceService()
