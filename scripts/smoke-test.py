"""Kiểm thử API qua Nginx, chờ tối đa 120 giây."""
import json
import os
import sys
import time
from urllib.request import urlopen
from pathlib import Path

values = dict(line.strip().split("=", 1) for line in Path("student.env").read_text().splitlines()
              if line.strip() and not line.lstrip().startswith("#"))
port = os.environ.get("SMOKE_PORT", values["APP_PORT"])
url = f"http://127.0.0.1:{port}/api/equipment"
for i in range(60):
    try:
        with urlopen(url, timeout=3) as r:
            data = json.load(r)
            assert r.status == 200
            assert data["examCode"] == "004"
            assert data["student"]["id"] == values["STUDENT_ID"].strip().strip('"').strip("'")
            assert len(data["items"]) == 8
            assert [item["id"] for item in data["items"]] == list(range(1, 9))
            assert all({"name", "location", "status"} <= item.keys() for item in data["items"])
        print("Smoke test thành công:", url, "8 bản ghi")
        break
    except Exception as exc:
        if i == 59:
            sys.exit(f"Smoke test thất bại: {exc}")
        time.sleep(2)
