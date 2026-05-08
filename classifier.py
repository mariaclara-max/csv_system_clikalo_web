# classifier.py
import re
import logging
from pathlib import Path
from datetime import datetime

LOGGER = logging.getLogger(__name__)

PATTERNS = {
    "MAILBOX_NOT_FOUND": [r"\buser unknown\b",r"\bno such user\b",r"\brecipient not found\b"],

    "BOUNCED_BACK": [r"\bbounced back\b",r"\bbounce back\b", r"\binternal bounce\b"],

    "QUOTA_EXCEEDED": [r"\bquota\b", r"\bover quota\b",r"\bmailbox full\b",r"\bfull\b"],

    "CONNECTION_ERROR": [r"\btimeout\b",r"\bconnection\b",r"\brefused\b"],

    "BLOCKED_OR_SPAM": [r"\bblocked\b",r"\bspam\b",r"\brejected\b"],

    "SMTP_ERROR": [r"\bsmtp\b" ]
}


def clasificar_error(msg: str, log_dir: Path = None) -> str:

    if not isinstance(msg, str):
        return "UNKNOWN_ERROR"

    msg_low = msg.lower().strip()

    for category, patterns in PATTERNS.items():

        for pattern in patterns:

            if re.search(pattern, msg_low):
                return category

    if log_dir:

        unknown_log = log_dir / "unknown_messages.log"

        with open(unknown_log, "a", encoding="utf-8") as f:

            f.write(
                f"[{datetime.now()}] "
                f"ERROR NO RECONOCIDO: {msg}\n"
            )

    return "UNKNOWN_ERROR"