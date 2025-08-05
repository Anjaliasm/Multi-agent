# setup_database.py

from agents.database_agent import DatabaseAgent

def main():
    print("🔧 Setting up the job screening database...")
    db_agent = DatabaseAgent()

    try:
        db_agent.setup_database()
        print("✅ Database and tables created successfully!")
    except Exception as e:
        print(f"❌ Failed to set up the database: {e}")

if __name__ == "__main__":
    main()
