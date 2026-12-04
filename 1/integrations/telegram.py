"""
================================================================================
MODULE    : Telegram notifier (approval gates + loop interruptions)
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
import urllib.parse
import urllib.request

from integrations.http import has_key, is_dry_run


class Notifier:
    """Sends owner alerts to Telegram, and mirrors them to the console."""

    def __init__(self, echo: bool = True):
        self.token = os.getenv("TELEGRAM_BOT_TOKEN", "")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID", "")
        self.echo = echo
        self.sent: list[dict] = []

    @property
    def live(self) -> bool:
        return has_key("TELEGRAM_BOT_TOKEN") and bool(self.chat_id) and not is_dry_run()

    def send(self, text: str) -> dict:
        record = {"text": text, "channel": "telegram", "delivered": False}
        if not self.live:
            record["mode"] = "dry-run"
            self.sent.append(record)
            return record
        url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        data = urllib.parse.urlencode({"chat_id": self.chat_id, "text": text}).encode()
        try:
            with urllib.request.urlopen(url, data=data, timeout=10) as response:
                record["delivered"] = response.status == 200
        except Exception as exc:
            record["error"] = str(exc)
        self.sent.append(record)
        return record
