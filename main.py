import sys
from todo.commands import add_task, list_tasks

def main():
    # Простая проверка, что переданы аргументы
    if len(sys.argv) < 2:
        print("Использование: python main.py [add|list]")
        return

    cmd = sys.argv[1]

    if cmd == "add":
        if len(sys.argv) < 3:
            print("Ошибка: укажите текст задачи. Пример: python main.py add 'Купить хлеб'")
            return
        title = sys.argv[2]
        add_task(title)
    elif cmd == "list":
        list_tasks()

if __name__ == "__main__":
    main()
