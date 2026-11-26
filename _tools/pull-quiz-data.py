#!/usr/bin/env python3
"""拉「(漏斗)能力測驗」分頁的作答資料做計分分布分析。

唯讀。只取 Q1–Q12（12 小肌群 1–5 原始分）＋場景／來源／收入欄，
不輸出姓名、Email、頭像、userId。輸出 quiz-answers.csv（已 gitignore）。

憑證＝服務帳號（2026-11-26 老師口頭批准唯讀使用）。
"""
import csv
import os
import sys

import gspread
from google.oauth2.service_account import Credentials

SS_ID = "1fMwV0xE14XFhiBNTP5IYWjGZkLzPTW9Ur1XS9_b6lyo"
TAB = "(漏斗)能力測驗"
CRED = "/Users/ivor/comconvertai/1-linebot/annoy-bot/google_credentials.json"
KEEP = ["時間", "吸引肌肉", "信任肌肉", "專業肌肉", "推進肌肉", "收入等級", "年收目標",
        "客戶來源", "主能力", "副能力", "對象情境", "對象需求", "情境最吃哪塊"] + \
       ["Q%d" % i for i in range(1, 13)]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quiz-answers.csv")

creds = Credentials.from_service_account_file(
    CRED, scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"])
rows = gspread.authorize(creds).open_by_key(SS_ID).worksheet(TAB).get_all_values()
if not rows:
    sys.exit("空分頁")

head = rows[0]
idx = [(c, head.index(c)) for c in KEEP if c in head]
missing = [c for c in KEEP if c not in head]

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow([c for c, _ in idx])
    for r in rows[1:]:
        w.writerow([r[i] if i < len(r) else "" for _, i in idx])

print("分頁欄數 %d／資料列 %d" % (len(head), len(rows) - 1))
print("取用欄位 %d：%s" % (len(idx), ", ".join(c for c, _ in idx)))
if missing:
    print("找不到的欄位：%s" % ", ".join(missing))
print("已寫出 %s" % OUT)
