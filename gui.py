# gui.py

import tkinter as tk
from tkinter import messagebox
from linked_list import SinglyLinkedList

# Create Linked List Object
sll = SinglyLinkedList()


def insert_node():
    data = entry.get()

    if data == "":
        messagebox.showwarning("Warning", "Enter a value")
        return

    sll.insert(data)
    messagebox.showinfo("Success", "Node Inserted")
    entry.delete(0, tk.END)
    display_list()


def delete_node():
    data = entry.get()

    if data == "":
        messagebox.showwarning("Warning", "Enter a value")
        return

    if sll.delete(data):
        messagebox.showinfo("Success", "Node Deleted")
    else:
        messagebox.showerror("Error", "Node Not Found")

    entry.delete(0, tk.END)
    display_list()


def display_list():
    output.config(text=sll.traverse())


# GUI Window
root = tk.Tk()
root.title("Singly Linked List")
root.geometry("400x300")

title = tk.Label(root,
                 text="Singly Linked List Operations",
                 font=("Arial", 14, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, width=25)
entry.pack(pady=5)

insert_btn = tk.Button(root,
                       text="Insert",
                       width=15,
                       command=insert_node)
insert_btn.pack(pady=5)

delete_btn = tk.Button(root,
                       text="Delete",
                       width=15,
                       command=delete_node)
delete_btn.pack(pady=5)

traverse_btn = tk.Button(root,
                         text="Traverse",
                         width=15,
                         command=display_list)
traverse_btn.pack(pady=5)

output = tk.Label(root,
                  text="List is Empty",
                  fg="blue",
                  font=("Arial", 12))
output.pack(pady=20)

root.mainloop()
