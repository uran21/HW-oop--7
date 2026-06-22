import sqlite3
from datetime import datetime

DB_PATH = 'db/todo.db'


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                task      TEXT    NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                priority  TEXT    NOT NULL DEFAULT 'medium',
                date      DATE    NOT NULL
            )
        ''')
       
        try:
            conn.execute('ALTER TABLE tasks ADD COLUMN priority TEXT NOT NULL DEFAULT "medium"')
        except sqlite3.OperationalError:
            pass  


def add_task(task: str, priority: str = 'medium') -> int:
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            'INSERT INTO tasks (task, priority, date) VALUES (?, ?, ?)',
            (task, priority, now)
        )
        return cursor.lastrowid


def get_tasks(filter_type: str = 'all'):
    with sqlite3.connect(DB_PATH) as conn:
        if filter_type == 'completed':
            rows = conn.execute(
                'SELECT id, task, completed, priority, date FROM tasks WHERE completed = 1'
            ).fetchall()
        elif filter_type == 'uncompleted':
            rows = conn.execute(
                'SELECT id, task, completed, priority, date FROM tasks WHERE completed = 0'
            ).fetchall()
        else:
            rows = conn.execute(
                'SELECT id, task, completed, priority, date FROM tasks'
            ).fetchall()
        return rows


def update_task(task_id: int, new_task: str = None, completed: int = None, priority: str = None):
    with sqlite3.connect(DB_PATH) as conn:
        if new_task is not None:
            conn.execute('UPDATE tasks SET task = ? WHERE id = ?', (new_task, task_id))
        if completed is not None:
            conn.execute('UPDATE tasks SET completed = ? WHERE id = ?', (completed, task_id))
        if priority is not None:
            conn.execute('UPDATE tasks SET priority = ? WHERE id = ?', (priority, task_id))


def delete_task(task_id: int):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))