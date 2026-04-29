import sys
import json
import os
from datetime import datetime

TASKS_FILE = "task.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return [0]
    with open(TASKS_FILE, "r") as f:
        return json.load(f)
    
def save_task(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, ident = 2)
        
def main():
    args = sys.argv[1:]  

    if not args:
        print("Uso: task-cli <comando> [argumentos]")
        return

    command = args[0]

    if command == "add":
        print("comando add reconhecido")  
    elif command == "list":
        print("comando list reconhecido")  
    elif command == "delete":
        print("comando delete reconhecido")  
    elif command == "update":
        print("comando update reconhecido")  
    elif command == "mark-in-progress":
        print("comando mark-in-progress reconhecido")  
    elif command == "mark-done":
        print("comando mark-done reconhecido")  
    else:
        print(f"Comando '{command}' não reconhecido.")
        

if __name__ == "__main__":
    main()