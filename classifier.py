def clasificar_error(msg: str) -> str:
    msg = str(msg).lower()

    if "bounced back" in msg or "bounce" in msg:
        return "BOUNCED_BACK"

    if any(x in msg for x in ["quota", "full", "over quota"]):
        return "QUOTA_EXCEEDED"

    if any(x in msg for x in ["user unknown", "no such user"]):
        return "MAILBOX_NOT_FOUND"

    if any(x in msg for x in ["timeout", "connection", "refused"]):
        return "CONNECTION_ERROR"

    if any(x in msg for x in ["blocked", "spam", "rejected"]):
        return "BLOCKED_OR_SPAM"

    if "smtp" in msg:
        return "SMTP_ERROR"

    return "UNKNOWN_ERROR"