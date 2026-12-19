import sqlite3

DB_PATH = "tasks.db"

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    sql = """
    CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'MEDIUM',
            done INTEGER NOT NULL DEFAULT 0
    )
    """
    with get_connection() as conn:
        conn.execute(sql)
        conn.commit()

def add_task(title: str, priority: str=  "MEDIUM") -> int:
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, priority) VALUES (?, ?)",
            (title, priority)
        )
        conn.commit()
        if cur.lastrowid is None:
            raise RuntimeError("Failed to insert task")
        return cur.lastrowid

def mark_done(task_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE tasks SET done = 1 WHERE id = ?",
            (task_id,)
        )
        conn.commit()
        return cur.rowcount > 0

def list_tasks() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, title, priority, done FROM tasks ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]

def delete_task(task_id: int) -> bool:
    with get_connection() as conn:
        cur = conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        conn.commit()
        return cur.rowcount > 0