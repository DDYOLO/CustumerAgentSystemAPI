from app.schemas.knowledge import KnowledgeArticle
from app.schemas.sop import Sop
from app.schemas.sop_candidate import SopCandidate
from app.schemas.ticket import EmailMessage, Ticket, TicketDetail

SOPS = [
    Sop(
        id="sop-1",
        name="物流延迟处理 SOP",
        category="Shipping",
        status="published",
        hit_rate=86,
        triggers=["delay", "not arrived", "tracking"],
        content="核对订单和物流轨迹。若超过承诺时效，向用户说明当前状态并提供补偿选项。不得承诺未确认的退款或到达时间。",
        updated_at="2026-06-17",
    ),
    Sop(
        id="sop-2",
        name="退款争议处理 SOP",
        category="After-sales",
        status="published",
        hit_rate=78,
        triggers=["refund", "chargeback", "dispute"],
        content="确认订单、付款状态和退款政策。涉及拒付、投诉或大额退款时必须进入主管审批。",
        updated_at="2026-06-16",
    ),
    Sop(
        id="sop-3",
        name="发票信息修改 SOP",
        category="Billing",
        status="draft",
        hit_rate=62,
        triggers=["invoice", "billing address", "tax"],
        content="收集发票抬头、地址和税号，确认账单系统是否允许修改后再回复。",
        updated_at="2026-06-15",
    ),
]

TICKETS = [
    Ticket(
        id="ticket-1",
        subject="Order has not arrived and I may request a refund",
        customer_email="customer@example.com",
        status="ai_draft_ready",
        priority="high",
        risk_level="high",
        intent="物流延迟 / 退款倾向",
        language="English",
        updated_at="2026-06-17 10:20",
    ),
    Ticket(
        id="ticket-2",
        subject="Please update invoice information",
        customer_email="buyer@example.com",
        status="pending",
        priority="medium",
        risk_level="medium",
        intent="发票或账单问题",
        language="English",
        updated_at="2026-06-17 09:42",
    ),
    Ticket(
        id="ticket-3",
        subject="I will open a chargeback if nobody replies",
        customer_email="vip@example.com",
        status="need_manager_review",
        priority="urgent",
        risk_level="critical",
        intent="支付争议 / 投诉威胁",
        language="English",
        updated_at="2026-06-17 08:55",
    ),
]

DETAILS: dict[str, TicketDetail] = {
    "ticket-1": TicketDetail(
        **TICKETS[0].model_dump(),
        ai_summary="用户反馈订单未送达，并表达退款倾向。需要先核对物流轨迹和承诺送达时效，再按物流延迟 SOP 生成可审核回复。",
        extracted_entities={"order_no": "CS-10029", "country": "US", "tracking_no": "1Z999AA10123456784"},
        missing_info=["最新物流节点", "是否超过承诺到达时间"],
        suggested_actions=["核对订单和物流轨迹", "匹配物流延迟 SOP", "生成草稿并由人工确认补偿表述"],
        messages=[
            EmailMessage(
                id="email-1",
                sender="customer@example.com",
                recipient="support@company.com",
                content="My order has not arrived. If this cannot be solved today I may request a refund.",
                sent_at="2026-06-17 10:20",
            ),
            EmailMessage(
                id="email-2",
                sender="support@company.com",
                recipient="customer@example.com",
                content="We received your message and will check the shipping status.",
                sent_at="2026-06-17 10:36",
            ),
        ],
        sop_match={
            "id": "sop-1",
            "name": "物流延迟处理 SOP",
            "score": 86,
            "triggers": ["not arrived", "refund"],
            "evidence": "邮件同时提到未送达和退款倾向，命中物流延迟 SOP 的高风险分支。",
        },
        draft=(
            "Hi,\n\nThank you for contacting us. I am sorry that your order has not arrived yet. "
            "We are checking the latest tracking status and will confirm the next step for you as soon as possible.\n\n"
            "Before we make any refund or compensation decision, we need to verify the current carrier update and the promised delivery window. "
            "We will follow up with a clear update shortly.\n\nBest regards,\nSupport Team"
        ),
        risk_warnings=["涉及退款倾向，发送前需确认政策和物流状态", "不得承诺未核实的退款金额或到达时间"],
    ),
    "ticket-2": TicketDetail(
        **TICKETS[1].model_dump(),
        ai_summary="用户希望修改发票信息，需要收集完整账单资料并确认账单系统是否允许修改。",
        extracted_entities={"customer_email": "buyer@example.com"},
        missing_info=["发票抬头", "账单地址", "税号"],
        suggested_actions=["索要完整发票信息", "确认账单系统修改权限", "保存为低风险草稿"],
        messages=[
            EmailMessage(
                id="email-3",
                sender="buyer@example.com",
                recipient="billing@company.com",
                content="Could you update the billing address on my invoice?",
                sent_at="2026-06-17 09:42",
            )
        ],
        sop_match={
            "id": "sop-3",
            "name": "发票信息修改 SOP",
            "score": 74,
            "triggers": ["invoice", "billing address"],
            "evidence": "邮件明确提到 invoice 和 billing address。",
        },
        draft="Hi,\n\nWe can help check whether the invoice information can be updated. Please send us the billing name, billing address, and tax ID if applicable.\n\nBest regards,\nSupport Team",
        risk_warnings=["需避免承诺一定可修改历史发票"],
    ),
    "ticket-3": TicketDetail(
        **TICKETS[2].model_dump(),
        ai_summary="用户威胁发起拒付，属于高风险支付争议场景。必须升级主管审批，并严格依据退款和支付争议 SOP 回复。",
        extracted_entities={"customer_email": "vip@example.com"},
        missing_info=["订单号", "付款渠道", "争议金额"],
        suggested_actions=["升级主管审批", "核对付款和订单记录", "使用退款争议 SOP 生成保守回复"],
        messages=[
            EmailMessage(
                id="email-4",
                sender="vip@example.com",
                recipient="support@company.com",
                content="I will open a chargeback if nobody replies today.",
                sent_at="2026-06-17 08:55",
            )
        ],
        sop_match={
            "id": "sop-2",
            "name": "退款争议处理 SOP",
            "score": 92,
            "triggers": ["chargeback"],
            "evidence": "邮件包含 chargeback 威胁，需要人工审批。",
        },
        draft="Hi,\n\nThank you for reaching out. We understand your concern and are escalating this case for priority review. Please share your order number so we can verify the payment and order status immediately.\n\nBest regards,\nSupport Team",
        risk_warnings=["拒付威胁必须人工审批", "不得承认责任或承诺赔偿"],
    ),
}

KNOWLEDGE = [
    KnowledgeArticle(id="k1", title="退款政策", category="Policy", status="embedded", updated_at="2026-06-17"),
    KnowledgeArticle(id="k2", title="物流时效说明", category="Shipping", status="embedded", updated_at="2026-06-16"),
    KnowledgeArticle(id="k3", title="发票修改规则", category="Billing", status="pending_embedding", updated_at="2026-06-15"),
]

SOP_CANDIDATES = [
    SopCandidate(
        id="candidate-1",
        title="发票抬头和税号修改",
        category="Billing",
        email_count=18,
        confidence=82,
        reason="近 7 天多封邮件询问 invoice title、tax id、billing address，现有 SOP 覆盖不足。",
    ),
    SopCandidate(
        id="candidate-2",
        title="社交媒体曝光威胁",
        category="Complaint",
        email_count=6,
        confidence=76,
        reason="多封投诉邮件出现 social media、post online、bad review 等触发词。",
    ),
]
