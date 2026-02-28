import tkinter as tk
from tkinter import ttk, messagebox

employees = []

def add_employee():
    name = entry_name.get()
    surname = entry_surname.get()
    age = entry_age.get()
    position = combo_position.get()
    salary = entry_salary.get()

    
    if not name or not surname or not age or not position or not salary:
        messagebox.showerror("Ошибка", "Заполните все поля!")
        return

    
    if not age.isdigit() or not salary.isdigit():
        messagebox.showerror("Ошибка", "Возраст и зарплата должны быть числами!")
        return

    employee = {
        "name": name,
        "surname": surname,
        "age": int(age),
        "position": position,
        "salary": int(salary)
    }

    employees.append(employee)
    sort_employees()
    display_employees()
    clear_fields()

def sort_employees():
    employees.sort(key=lambda x: x["salary"])

def display_employees():
    for widget in frame_list.winfo_children():
        widget.destroy()

    for index, emp in enumerate(employees):
        bg_color = "white"
        if emp["salary"] > 100000:
            bg_color = "#ffcccc"

        frame = tk.Frame(frame_list, bg=bg_color)
        frame.pack(fill="x", pady=2)

        text = f"{emp['name']} {emp['surname']}, {emp['age']} лет, {emp['position']} — {emp['salary']} сом"
        label = tk.Label(frame, text=text, bg=bg_color)
        label.pack(side="left", padx=5)

        btn_delete = tk.Button(frame, text="Удалить",
                               command=lambda i=index: delete_employee(i))
        btn_delete.pack(side="right", padx=5)

def delete_employee(index):
    employees.pop(index)
    display_employees()

def clear_fields():
    entry_name.delete(0, tk.END)
    entry_surname.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_salary.delete(0, tk.END)
    combo_position.set("")


root = tk.Tk()
root.title("Каталог сотрудников")
root.geometry("600x500")


tk.Label(root, text="Имя").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Фамилия").pack()
entry_surname = tk.Entry(root)
entry_surname.pack()

tk.Label(root, text="Возраст").pack()
entry_age = tk.Entry(root)
entry_age.pack()

tk.Label(root, text="Должность").pack()
combo_position = ttk.Combobox(root, values=[
    "Разработчик",
    "Дизайнер",
    "Менеджер",
    "Тестировщик"
])
combo_position.pack()

tk.Label(root, text="Зарплата").pack()
entry_salary = tk.Entry(root)
entry_salary.pack()

tk.Button(root, text="Добавить сотрудника", command=add_employee).pack(pady=10)


frame_list = tk.Frame(root)
frame_list.pack(fill="both", expand=True)

root.mainloop()