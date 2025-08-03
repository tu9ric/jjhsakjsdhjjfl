import sqlite3

conn = sqlite3.connect('logins.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS users (id_users integer primary key, login text, password text)''')
cursor.execute(''' INSERT INTO users (login, password) VALUES ('admin','admin')''')
cursor.execute('''UPDATE users SET password = '123456' WHERE login = 'admin' ''')
cursor.execute('''SELECT * FROM users ''')
conn.commit()
print(cursor.fetchall())











conn.close()
