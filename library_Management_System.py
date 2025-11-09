
import tkinter as tk 
from tkinter import messagebox
# from tkinter import *

# pro = Tk()
# # pro.mainloop()

# pro.title("library mangement system")
# username_label = tk.Label( pro , text="user name" , fg = "white", bg="black")
# username_label.place(x= 3, y = 8)
# username_label.pack()


# pro.mainloop()

class LibraryManagement:
    
    def __init__(self, master):
        self.master = master
        self.master.title("Library Management System")
        self.master.geometry('400x400')
        self.master.config(bg='#708090')
        self.books = []
        self.lend_list = []
        self.username = ""
        self.password = ""
        self.librarians = []
        #labels
        self.login_label = tk.Label(self.master, text=' Library Management System', font=('Helvetica', 16), bg='#708090', fg='white')
        self.login_label.pack()
        self.username_label = tk.Label(self.master, text=' username', font=('Helvetica', 12), bg= '#708090', fg='white')
        self.username_label.pack()
        self.username_entry = tk.Entry(self.master, font=('Helvetica', 12))
        self.username_entry.pack()
        self.password_label = tk.Label(self.master, text=' password', font=('Helvetica', 12), bg= '#708090', fg='white')
        self.password_label.pack()
        self.password_entry = tk.Entry(self.master, font=('Helvetica', 12), show='*')
        self.password_entry.pack()
        # login
        self.login_button = tk.Button(self.master, text="login", command=self.login, font=("Helvetica", 12), )
        self.login_button.pack()
        self.register_button = tk.Button(self.master, text="Register", command=self.Register, font=("Helvetica", 12))
        self.register_button.pack()



    def login(self):
        self.username = self.username_entry.get()
        self.password = self.password_entry.get()
        for librarian in self.librarians:
            if self.username == librarian[0] and self.password == librarian[1] :
                self.username_entry.delete(0,tk.END)
                self.password_entry.delete(0,tk.END)
                self.username_label.destroy()
                self.password_label.destroy()
                self.login_label.destroy()
                self.login_button.destroy()
                self.username_entry.destroy()
                self.password_entry.destroy()
                self.register_button.destroy()
                self.Library_Management_screen()
                return
        messagebox.showerror("Error","Invalid username or password")

    def Register (self):
        self.username = self.username_entry.get()
        self.password = self.password_entry.get()
        self.librarians.append([self.username, self.password])
        # self.librarians.append(self.password)
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0,tk.END)
    def Library_Management_screen(self):
        self.add_book_label = tk.Label(self.master, text= "Add Book", font=("Helvetica", 16), bg='#708090', fg='white')
        self.add_book_label.pack()
        self.add_book_entry = tk.Entry(self.master, font=('Helvetica', 12), bg='#708090', fg='white')
        self.add_book_entry.pack()
        self.add_book_button = tk.Button(self.master, text="add book", command=self.add_book, font=("Helvetica", 12))
        self.add_book_button.pack()
        self.remove_book_label = tk.Label(self.master, text= "Remove Book", font=("Helvetica", 16), bg='#708090', fg='white')
        self.remove_book_label.pack()
        self.remove_book_entry = tk.Entry(self.master, font=('Helvetica', 12), bg='#708090', fg='white')
        self.remove_book_entry.pack()
        self.remove_book_button = tk.Button(self.master, text="remove book", command=self.remove_book)
        self.remove_book_button.pack()
        self.issue_book_label = tk.Label(self.master, text= "Issue Book", font=("Helvetica", 16), bg='#708090', fg='white')
        self.issue_book_label.pack()
        self.issue_book_entry = tk.Entry(self.master, font=('Helvetica', 12), bg='#708090', fg='white')
        self.issue_book_entry.pack()
        self.Issue_book_button = tk.Button(self.master, text="Issue Book", command=self.issue_book, font=("Helvetica", 12))
        self.Issue_book_button.pack()
        self.view_book_button = tk.Button(self.master, text="View Book", command=self.view_book, font=("Helvetica", 12))
        self.view_book_button.pack()
    def add_book(self):
        book = self.add_book_entry.get()
        self.books.append(book)
        messagebox.showinfo('Success', 'Book added successfully')
        self.add_book_entry.delete(0, tk.END)
    def remove_book(self):
        book = self.remove_book_entry.get()
        # for book in self.books:
        #     if book == self.book:
        #         self.books.remove(book)
        #         messagebox.showinfo('Success', "Book Removed successfuly")
        #     else:
        #         messagebox.showerror('Error', 'Book not found')
        if book in self.books:
            self.books.remove(book)
            messagebox.showinfo('Success', "Book Removed successfuly")
        else:
                messagebox.showerror('Error', 'Book not found')
        self.remove_book_entry.delete(0, tk.END)
    def issue_book(self):
        book = self.issue_book_entry.get()
        if book in self.books:
            self.lend_list.append(book)
            self.books.remove(book)
            messagebox.showinfo("Success", "Book issued successfuly")
        else:
            messagebox.showerror("Error"," book not find ")
    def view_book(self):
        message = "\n".join(self.books)
        messagebox.showinfo("books",message)


if __name__ == '__main__':
    root = tk.Tk()
    app = LibraryManagement(root)
    root.mainloop()









