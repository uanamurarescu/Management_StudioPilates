from scripts.create_tables import create_tables

def init_db():
    print("Creating the tables...")
    create_tables()
    print("schema.sql applied")
if __name__ == "__main__":
    init_db()