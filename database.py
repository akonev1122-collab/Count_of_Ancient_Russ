import sqlite3

connection = sqlite3.connect('user_count.db')
cursor = connection.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS Error_count(id INT, err INT)")

def add_user(id):
    cursor.execute('INSERT INTO Error_count (id, err) VALUES (?, ?)', (id, 0))
    connection.commit()


    
def err_user(id):
    cursor.execute(f'UPDATE Error_count SET err = err + 1 WHERE id = {id};')
    connection.commit()

def check_err(id):
    errs = cursor.execute(f'SELECT err FROM Error_count WHERE id = {id};').fetchone()
    connection.commit()
    return errs

def clear(id):
    cursor.execute(f'UPDATE Error_count SET err = 0 WHERE id = {id};')
    connection.commit()


def get_spisok():
    users = cursor.execute('SELECT DISTINCT id FROM Error_count;').fetchall()
    return [id[0] for id in users]

def get_quantity():
    return len(get_spisok())
