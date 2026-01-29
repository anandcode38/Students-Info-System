import tkinter as tk
from tkinter import messagebox
import mysql.connector as mysql

cn = None

# ---------------- DB CONNECTION ----------------
def getconnection():
    global cn
    try:
        cn = mysql.connect(
            host="localhost",
            user="root",
            password="Anand@123",
            database="sis"
        )
    except mysql.Error as e:
        messagebox.showerror("DB Error", str(e))
        exit()

# ---------------- CREATE STUDENT ----------------
def create_student():
    w = tk.Toplevel()
    w.title("Create Student")
    w.geometry("300x400")

    labels = ["Roll No", "Name", "Course", "Date (YYYY-MM-DD)", "Fee"]
    entries = []

    for text in labels:
        tk.Label(w, text=text, font=("Arial", 12)).pack()
        e = tk.Entry(w, font=("Arial", 12))
        e.pack()
        entries.append(e)

    def add_student():
        try:
            rno = int(entries[0].get())
            name = entries[1].get()
            course = entries[2].get()
            doj = entries[3].get()
            fee = float(entries[4].get())

            c = cn.cursor()
            c.execute(
                "INSERT INTO students (rollno,name,course,doj,fee) VALUES (%s,%s,%s,%s,%s)",
                (rno, name, course, doj, fee)
            )
            cn.commit()
            messagebox.showinfo("Success", "Student Added")
            c.close()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(w, text="Add", command=add_student).pack(pady=5)
    tk.Button(w, text="Close", command=w.destroy).pack()

# ---------------- UPDATE STUDENT ----------------
def update_student():
    w = tk.Toplevel()
    w.title("Update Student")
    w.geometry("300x200")

    tk.Label(w, text="Roll No").pack()
    rno = tk.Entry(w)
    rno.pack()

    tk.Label(w, text="New Fee").pack()
    fee = tk.Entry(w)
    fee.pack()

    def update():
        c = cn.cursor()
        c.execute(
            "UPDATE students SET fee=%s WHERE rollno=%s",
            (fee.get(), rno.get())
        )
        if c.rowcount > 0:
            cn.commit()
            messagebox.showinfo("Success", "Student Updated")
        else:
            messagebox.showerror("Error", "Invalid Roll No")
        c.close()

    tk.Button(w, text="Update", command=update).pack()
    tk.Button(w, text="Close", command=w.destroy).pack()

# ---------------- LIST STUDENTS ----------------
def list_students():
    w = tk.Toplevel()
    w.title("Student List")
    w.geometry("600x300")

    c = cn.cursor()
    c.execute("SELECT * FROM students")
    rows = c.fetchall()

    headers = ["RollNo", "Name", "Course", "DOJ", "Fee"]
    for col, h in enumerate(headers):
        tk.Label(w, text=h, font=("Arial", 12, "bold")).grid(row=0, column=col)

    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            tk.Label(w, text=val).grid(row=r, column=c)

    c.close()

# ---------------- SEARCH STUDENT ----------------
def search_student():
    w = tk.Toplevel()
    w.title("Search Student")
    w.geometry("300x200")

    tk.Label(w, text="Roll No").pack()
    rno = tk.Entry(w)
    rno.pack()

    def search():
        c = cn.cursor()
        c.execute(
            "SELECT name,course,doj,fee FROM students WHERE rollno=%s",
            (rno.get(),)
        )
        row = c.fetchone()
        if row:
            messagebox.showinfo("Student", f"Name:{row[0]}\nCourse:{row[1]}\nDOJ:{row[2]}\nFee:{row[3]}")
        else:
            messagebox.showerror("Error", "Invalid Roll No")
        c.close()

    tk.Button(w, text="Search", command=search).pack()
    tk.Button(w, text="Close", command=w.destroy).pack()

# ---------------- DELETE STUDENT ----------------
def delete_student():
    w = tk.Toplevel()
    w.title("Delete Student")
    w.geometry("300x200")

    tk.Label(w, text="Roll No").pack()
    rno = tk.Entry(w)
    rno.pack()

    def delete():
        c = cn.cursor()
        c.execute("DELETE FROM students WHERE rollno=%s", (rno.get(),))
        if c.rowcount > 0:
            cn.commit()
            messagebox.showinfo("Success", "Student Deleted")
        else:
            messagebox.showerror("Error", "Invalid Roll No")
        c.close()

    tk.Button(w, text="Delete", command=delete).pack()
    tk.Button(w, text="Close", command=w.destroy).pack()

# ---------------- MAIN MENU ----------------
def main_menu():
    mw = tk.Tk()
    mw.title("Student Information System")
    mw.geometry("300x300")

    tk.Button(mw, text="Create Student", command=create_student).pack(fill="x")
    tk.Button(mw, text="Update Student", command=update_student).pack(fill="x")
    tk.Button(mw, text="List Students", command=list_students).pack(fill="x")
    tk.Button(mw, text="Search Student", command=search_student).pack(fill="x")
    tk.Button(mw, text="Delete Student", command=delete_student).pack(fill="x")

    mw.mainloop()

# ---------------- LOGIN WINDOW ----------------
def main_window():
    getconnection()

    w = tk.Tk()
    w.title("Login")
    w.geometry("300x200")

    tk.Label(w, text="Username").pack()
    user = tk.Entry(w)
    user.pack()

    tk.Label(w, text="Password").pack()
    pwd = tk.Entry(w, show="*")
    pwd.pack()

    def signin():
        c = cn.cursor()
        c.execute(
            "SELECT * FROM users WHERE uname=%s AND pwd=%s",
            (user.get(), pwd.get())
        )
        if c.fetchone():
            w.destroy()
            main_menu()
        else:
            messagebox.showerror("Error", "Invalid Login")
        c.close()

    tk.Button(w, text="Signin", command=signin).pack()
    w.mainloop()

# ---------------- START APP ----------------
main_window()
