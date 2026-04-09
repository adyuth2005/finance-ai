import sqlite3

conn = sqlite3.connect("database.db")
conn.execute("DELETE FROM users")
conn.commit()
conn.close()

print("Cleaned users")