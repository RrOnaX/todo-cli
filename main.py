from todo.commands import add_task, list_tasks, mark_done, remove_task

# в main:
    elif cmd == "done":
        mark_done(int(sys.argv[2]))
    elif cmd == "remove":
        remove_task(int(sys.argv[2]))

python main.py add "ronaxgoodplayer454545@gmail.com"
python main.py list
python main.py done 1
python main.py list
python main.py remove 2

git add todo/commands.py main.py
git commit -m "feat: add 'done' and 'remove' commands"
git push -u origin feature/done-remove