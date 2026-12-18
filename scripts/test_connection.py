from app.db import run_select

result = run_select(
    "SELECT DATABASE() AS db_name, 'Connected successfully!' AS status;"
)
print(result)