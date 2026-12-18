from app.db import run_select

tables = run_select("SHOW TABLES;")

print("Existing tables:")
for t in tables:
    print("-", t[0])