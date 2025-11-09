import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Manager")

        # Create a list to hold the tasks
        self.tasks = []

        # Create the UI elements
        self.create_widgets()

    def create_widgets(self):
        # Entry box for new tasks
        self.task_entry = tk.Entry(self.root, width=30)
        self.task_entry.grid(row=0, column=0, padx=10, pady=10)

        # Button to add a task
        self.add_button = tk.Button(self.root, text="Add Task", width=15, command=self.add_task)
        self.add_button.grid(row=0, column=1, padx=10, pady=10)

        # Listbox to display tasks
        self.task_listbox = tk.Listbox(self.root, height=10, width=50, selectmode=tk.SINGLE)
        self.task_listbox.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        # Button to delete a task
        self.delete_button = tk.Button(self.root, text="Delete Task", width=15, command=self.delete_task)
        self.delete_button.grid(row=2, column=0, padx=10, pady=10)

        # Button to mark a task as completed
        self.complete_button = tk.Button(self.root, text="Complete Task", width=15, command=self.complete_task)
        self.complete_button.grid(row=2, column=1, padx=10, pady=10)

    def add_task(self):
        task = self.task_entry.get()
        if task != "":
            self.tasks.append(task)
            self.update_task_listbox()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def delete_task(self):
        try:
            selected_task_index = self.task_listbox.curselection()[0]
            del self.tasks[selected_task_index]
            self.update_task_listbox()
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def complete_task(self):
        try:
            selected_task_index = self.task_listbox.curselection()[0]
            self.tasks[selected_task_index] = f"{self.tasks[selected_task_index]} - Completed"
            self.update_task_listbox()
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to mark as completed.")

    def update_task_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)

# Set up the main application window
root = tk.Tk()

# Create the ToDoApp instance
app = TodoApp(root)

# Run the Tkinter main loop
root.mainloop()
