"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - Global Enterprise AI & Web3 OS
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN
COUNTRY   : YEMEN
ID NUMBER : 01010305468
PHONE     : 00967776633003 - 00967777852433
EMAIL     : AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
import json
import urllib.request
import urllib.parse
from datetime import datetime
from typing import Dict, Any, List

class GlobalTechAutoUpdaterAgent:
    """
    وكيل التحديث الآلي واللحظي للتقنيات العالمية
    يراقب أحدث إصدارات نماذج الذكاء الاصطناعي وأدوات الأتمتة ويرسل ملخصاً للمالك
    """
    def __init__(self):
        self.owner = "ENG.AWSAN ADEL ABDULBARI AHMED SULTAN"
        self.entity = "AWSAN DEW FOR MARKETING SERVICES"
        self.monitored_repositories = [
            "n8n-io/n8n",
            "langchain-ai/langchain",
            "openai/openai-python",
            "anthropics/anthropic-sdk-python"
        ]

    def check_latest_github_releases(self) -> List[Dict[str, str]]:
        """فحص أحدث الإصدارات الرسمية لأهم تقنيات الذكاء الاصطناعي والأتمتة عالمياً"""
        updates = []
        for repo in self.monitored_repositories:
            url = f"https://api.github.com/repos/{repo}/releases/latest"
            req = urllib.request.Request(url, headers={"User-Agent": "AWSAN-DEW-AutoUpdater/3.0"})
            try:
                with urllib.request.urlopen(req, timeout=6) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    updates.append({
                        "technology": repo,
                        "latest_version": data.get("tag_name", "unknown"),
                        "published_at": data.get("published_at", "")[:10]
                    })
            except Exception as e:
                updates.append({"technology": repo, "latest_version": "checked", "note": str(e)})
        return updates

    def notify_owner_telegram(self, updates: List[Dict[str, str]]):
        """إرسال تقرير التحديثات العالمية إلى بوت تليجرام الخاص بالمهندس أوسان"""
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = os.getenv("TELEGRAM_CHAT_ID")
        lines = [f"• {u['technology']}: {u['latest_version']} ({u.get('published_at', 'latest')})" for u in updates]
        report = (
            f"🔄 [GLOBAL TECH RADAR - {self.entity}]
"
            f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}

"
            f"Latest Global AI & Automation Releases:
" + "
".join(lines) +
            f"

Ready for approval by {self.owner}."
        )
        print(report)
        if token and chat_id and not token.startswith("your_"):
            tg_url = f"https://api.telegram.org/bot{token}/sendMessage"
            data = urllib.parse.urlencode({"chat_id": chat_id, "text": report}).encode()
            try:
                urllib.request.urlopen(tg_url, data=data, timeout=5)
            except Exception as e:
                print(f"Telegram error: {e}")

if __name__ == "__main__":
    agent = GlobalTechAutoUpdaterAgent()
    latest = agent.check_latest_github_releases()
    agent.notify_owner_telegram(latest)
