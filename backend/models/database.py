import sqlite3

def init_db():
    conn = sqlite3.connect('fitness_posture.db')
    cursor = conn.cursor()
    
    # Create users table if it doesn’t exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

# Run this file once to create the database
if __name__ == '__main__':
    init_db()
