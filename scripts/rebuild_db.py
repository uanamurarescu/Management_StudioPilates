from app.db import run_execute
from scripts.create_tables import create_tables

print("Dropping existing tables (if any)")

run_execute("DROP TABLE IF EXISTS client_log;")
run_execute("DROP TABLE IF EXISTS user_log;")

run_execute("DROP TABLE IF EXISTS Plati;")       # depends on Abonamente, Clienti
run_execute("DROP TABLE IF EXISTS Programari;")  # depends on Clienti, Sesiuni
run_execute("DROP TABLE IF EXISTS Review;")      # depends on Clienti, Antrenori
run_execute("DROP TABLE IF EXISTS Echipamente;") # depends on Sesiuni, Antrenori

run_execute("DROP TABLE IF EXISTS Abonamente;")  # depends on Clienti, Sesiuni, userC
run_execute("DROP TABLE IF EXISTS userC;")       # depends on Clienti
run_execute("DROP TABLE IF EXISTS Sesiuni;")     # depends on Antrenori

run_execute("DROP TABLE IF EXISTS Clienti;")
run_execute("DROP TABLE IF EXISTS Antrenori;")

print("Creating the tables from schema.sql...")
create_tables()

print("Rebuild complete!")

