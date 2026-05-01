import json
import os
import random
import tkinter as tk
from tkinter import ttk, messagebox

HISTORY_FILE = "history.json"
TASK_TYPES = ["учёба", "спорт", "работа"]

# Предопределённые задачи
TASKS = [
    {"text": "Прочитать статью", "type": "учёба"},
    {"text": "Повторить тему по информатике", "type": "учёба"},
    {"text": "Решить 5 задач", "type": "учёба"},
    {"text": "Сделать зарядку", "type": "спорт"},
    {"text": "Пройти 5000 шагов", "type": "спорт"},
    {"text": "Сделать растяжку", "type": "спорт"},
    {"text": "Проверить почту", "type": "работа"},
    {"text": "Составить план на день", "type": "работа"},
    {"text": "Разобрать рабочие заметки", "type": "работа"},
]

history = []


def load_history():
    """Загружает историю из JSON-файла."""
    global history
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)
        except json.JSONDecodeError:
            history = []


def save_history():
    """Сохраняет историю в JSON-файл."""
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


def update_history_list():
    """Обновляет список истории с учётом фильтра."""
    history_list.delete(0, tk.END)
    selected_type = filter_var.get()

    for item in history:
        if selected_type == "все" or item["type"] == selected_type:
            history_list.insert(tk.END, f'{item["text"]} — {item["type"]}')


def generate_task():
    """Выбирает случайную задачу и добавляет её в историю."""
    selected_type = filter_var.get()

    if selected_type == "все":
        available_tasks = TASKS
    else:
        available_tasks = [task for task in TASKS if task["type"] == selected_type]

    if not available_tasks:
        messagebox.showwarning("Нет задач", "Для выбранного типа нет задач.")
        return

    task = random.choice(available_tasks)
    result_label.config(text=f'Ваша задача: {task["text"]} ({task["type"]})')

    history.append(task.copy())
    save_history()
    update_history_list()


def add_task():
    """Добавляет новую задачу после проверки ввода."""
    task_text = task_entry.get().strip()
    task_type = add_type_var.get()

    if task_text == "":
        messagebox.showerror("Ошибка", "Задача не может быть пустой строкой.")
        return

    new_task = {"text": task_text, "type": task_type}
    TASKS.append(new_task)

    task_entry.delete(0, tk.END)
    messagebox.showinfo("Готово", "Новая задача добавлена.")


def clear_history():
    """Очищает историю задач."""
    if messagebox.askyesno("Очистка", "Вы действительно хотите очистить историю?"):
        history.clear()
        save_history()
        update_history_list()
        result_label.config(text="История очищена")


# ---------- GUI ----------
root = tk.Tk()
root.title("Random Task Generator")
root.geometry("620x520")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

title_label = ttk.Label(main_frame, text="Random Task Generator", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

filter_frame = ttk.Frame(main_frame)
filter_frame.pack(pady=5)

ttk.Label(filter_frame, text="Фильтр по типу:").pack(side="left", padx=5)
filter_var = tk.StringVar(value="все")
filter_combo = ttk.Combobox(
    filter_frame,
    textvariable=filter_var,
    values=["все"] + TASK_TYPES,
    state="readonly",
    width=15,
)
filter_combo.pack(side="left", padx=5)
filter_combo.bind("<<ComboboxSelected>>", lambda event: update_history_list())

generate_button = ttk.Button(main_frame, text="Сгенерировать задачу", command=generate_task)
generate_button.pack(pady=10)

result_label = ttk.Label(main_frame, text="Нажмите кнопку, чтобы получить задачу", font=("Arial", 12))
result_label.pack(pady=10)

add_frame = ttk.LabelFrame(main_frame, text="Добавить новую задачу", padding=10)
add_frame.pack(fill="x", pady=10)

task_entry = ttk.Entry(add_frame, width=45)
task_entry.pack(side="left", padx=5)

add_type_var = tk.StringVar(value="учёба")
add_type_combo = ttk.Combobox(
    add_frame,
    textvariable=add_type_var,
    values=TASK_TYPES,
    state="readonly",
    width=10,
)
add_type_combo.pack(side="left", padx=5)

add_button = ttk.Button(add_frame, text="Добавить", command=add_task)
add_button.pack(side="left", padx=5)

history_label = ttk.Label(main_frame, text="История задач:", font=("Arial", 12, "bold"))
history_label.pack(anchor="w", pady=(10, 5))

history_list = tk.Listbox(main_frame, height=12, width=75)
history_list.pack(pady=5)

clear_button = ttk.Button(main_frame, text="Очистить историю", command=clear_history)
clear_button.pack(pady=10)

load_history()
update_history_list()

root.mainloop()
