"""Kiểm tra student.env trước khi build và deploy."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent.parent

def read_env(path):
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")
        if not sep or not re.fullmatch(r"[A-Z][A-Z0-9_]*", key) or key in result:
            sys.exit("student.env: dòng không hợp lệ hoặc biến bị trùng.")
        result[key] = value.strip().strip('"').strip("'")
    return result

values = read_env(root / "student.env")
required = ("STUDENT_NAME", "STUDENT_ID", "STUDENT_CLASS", "EXAM_CODE", "APP_PORT",
            "COMPOSE_PROJECT_NAME", "APP_IMAGE", "POSTGRES_DB", "POSTGRES_USER",
            "POSTGRES_PASSWORD")
missing = [k for k in required if not values.get(k)]
if missing:
    sys.exit("student.env còn thiếu: " + ", ".join(missing))
if values["EXAM_CODE"] != "004" or values["POSTGRES_DB"] != "ptit_equipment_db":
    sys.exit("Không thay đổi EXAM_CODE hoặc POSTGRES_DB.")
port = values["APP_PORT"]
if not port.isdecimal() or not 8080 <= int(port) <= 65535:
    sys.exit("APP_PORT phải từ 8080 đến 65535.")
m = re.fullmatch(r"([a-z0-9]+(?:-[a-z0-9]+)*)-de004", values["COMPOSE_PROJECT_NAME"])
if not m or values["APP_IMAGE"] != "devops-final-de004-" + m.group(1):
    sys.exit("COMPOSE_PROJECT_NAME hoặc APP_IMAGE không đúng quy ước.")
if len(sys.argv) > 1 and sys.argv[1].split("/")[-1] != values["APP_IMAGE"]:
    sys.exit("Tên repository không khớp APP_IMAGE.")

print("student.env hợp lệ.")
