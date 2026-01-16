import tkinter as tk

def add_task():
    task = entry.get()
    if task != "":
        listbox_tasks.insert(tk.END, task)
        entry.delete(0, tk.END)
        update_stats()

def done_task():
    choice = listbox_tasks.curselection()
    if choice:
        task = listbox_tasks.get(choice)
        listbox_done.insert(tk.END, task)
        listbox_tasks.delete(choice)
        update_stats()

def update_stats():
    total = listbox_tasks.size() + listbox_done.size()
    done = listbox_done.size()
    label_stats.config(text=f"Виконано {done} із {total} справ")


win = tk.Tk()
win.title("Справи")
win.geometry("250x400")

entry = tk.Entry(win)
entry.pack()

tk.Button(win, text="Додати", command=add_task).pack()

tk.Label(win, text="Справи:").pack()
listbox_tasks = tk.Listbox(win)
listbox_tasks.pack()

tk.Button(win, text="Виконано", command=done_task).pack()

tk.Label(win, text="Виконані:").pack()
listbox_done = tk.Listbox(win)
listbox_done.pack()

label_stats = tk.Label(win, text="Виконано 0 із 0 справ")
label_stats.pack(pady=10)

win.mainloop()