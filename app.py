# -------------------------------
# ỨNG DỤNG TO-DO LIST SIÊU NHỎ
# -------------------------------

tasks = []   # danh sách công việc

def add_task(task_name):
    task = {"name": task_name, "completed": False}
    tasks.append(task)
    print(f"✔ Đã thêm: {task_name}")

def list_tasks():
    if not tasks:
        print("Danh sách công việc đang trống.")
        return
    
    print("\n--- DANH SÁCH CÔNG VIỆC ---")
    for i, task in enumerate(tasks, 1):
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{i}. {status} {task['name']}")
    print("---------------------------")

def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print(f"✔ Đã hoàn thành: {tasks[index]['name']}")
    else:
        print("❌ Chỉ số công việc không hợp lệ.")

def delete_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"🗑 Đã xóa: {removed['name']}")
    else:
        print("❌ Chỉ số công việc không hợp lệ.")

# -------------------------------
# CHƯƠNG TRÌNH CHÍNH
# -------------------------------

if __name__ == "__main__":
    print("Chào mừng đến với ứng dụng To-Do List!")

    add_task("Học Git và GitHub")
    add_task("Làm bài kiểm tra thực hành")
    add_task("Ôn lập trình Python")

    list_tasks()

    complete_task(1)
    list_tasks()

    delete_task(0)
    list_tasks()
