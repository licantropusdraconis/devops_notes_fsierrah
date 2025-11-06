
from infrastructure.file_repository import FileTaskRepository
from use_cases.task_service import TaskService

def main():
    repo = FileTaskRepository()
    service = TaskService(repo)

    while True:
        print("\n1. Crear tarea\n2. Listar tareas\n3. Borrar tarea\n4. Salir")
        choice = input("Selecciona una opción: ")

        if choice == "1":
            desc = input("Descripción de la tarea: ")
            task = service.create_task(desc)
            print(f"Tarea creada con ID: {task.id}")
        elif choice == "2":
            tasks = service.list_tasks()
            if not tasks:
                print("No hay tareas.")
            for t in tasks:
                print(f"{t['id']}: {t['description']}")
        elif choice == "3":
            task_id = input("ID de la tarea a borrar: ")
            try:
                service.delete_task(task_id)
                print("Tarea borrada.")
            except ValueError:
                print("Tarea no encontrada.")
        elif choice == "4":
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
