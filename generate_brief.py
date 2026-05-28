"""
Attalis Daily Brief — Automated Generator & Emailer
Runs via GitHub Actions at 06:30 AEST every weekday.
Uses Claude API with web search to pull real stories, then emails a Gmail-safe HTML brief.
"""

import json
import os
import smtplib
import sys
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

import anthropic

AEST = timezone(timedelta(hours=10))
NOW = datetime.now(AEST)
YESTERDAY = NOW - timedelta(days=1)
DATE_DISPLAY = NOW.strftime("%A, %-d %B %Y")
COVERAGE = YESTERDAY.strftime("%A, %-d %B")
YESTERDAY_STR = YESTERDAY.strftime("%d %B %Y")

RECIPIENT = os.environ.get("RECIPIENT_EMAIL", "novakavan2210@gmail.com")
SENDER = os.environ.get("GMAIL_ADDRESS", "")
APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD", "")

SYSTEM_PROMPT = "Brief generator prompt - see full file in repo"
USER_PROMPT = "Generate briefing"

def main():
    print("See full generate_brief.py in repo")

if __name__ == "__main__":
    main()
