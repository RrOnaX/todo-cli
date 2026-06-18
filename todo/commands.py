from todo.storage import load_tasks, save_tasks

def add_task(title):
    tasks = load_tasks()
    # Создаем новую задачу. ID делаем простым счетчиком
    new_id = len(tasks) + 1
    new_task = {"id": new_id, "title": title, "done": False}
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Задача '{title}' успешно добавлена с ID: {new_id}!")
