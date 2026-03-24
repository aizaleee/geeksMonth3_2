tast_table = """
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        date DATETIME NOT NULL
    )
"""

#crud - create - read - update - delete
# insert - select - update - delete

insert_task = ' INSERT INTO tasks (task, date) VALUES (?, ?)'

select_task = ' SELECT id, task, completed, date FROM tasks'

select_task_completed = ' SELECT id, task, completed, date FROM tasks WHERE completed = 1'

select_task_uncompleted = ' SELECT id, task, completed, date FROM tasks WHERE completed = 0'


# select_date = 'SELECT id, task, completed, date FROM tasks'

update_task = 'UPDATE tasks SET task = ? WHERE id = ?'

delete_task = 'DELETE FROM tasks WHERE id = ?'
