import sqlite3

class Database:
    def __init__(self, db_name="payroll.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                e_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                salary REAL NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)
        self.conn.commit()

    def insert_employee(self, e_id, name, salary, email):
        self.conn.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?)",
            (e_id, name, salary, email)
        )
        self.conn.commit()

    def fetch_all(self):
        return self.conn.execute("SELECT * FROM employees").fetchall()

    def update_salary(self, e_id, salary):
        self.conn.execute("UPDATE employees SET salary=? WHERE e_id=?", (salary, e_id))
        self.conn.commit()

    def update_name(self, e_id, name):
        self.conn.execute("UPDATE employees SET name=? WHERE e_id=?", (name, e_id))
        self.conn.commit()

    def update_email(self, e_id, email):
        self.conn.execute("UPDATE employees SET email=? WHERE e_id=?", (email, e_id))
        self.conn.commit()

    def delete_employee(self, e_id):
        self.conn.execute("DELETE FROM employees WHERE e_id=?", (e_id,))
        self.conn.commit()