import sqlite3
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

class employeeClass:
    def __init__(self, root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title(" BLW Inventory management system")
        self.root.resizable(0,0)
        self.root.config(bg="white")

 #----------TITLE-----------------
        image=Image.open("images/DLWLOGO.jpg")
        resized_image = image.resize((160, 160)) 
        self.icon_title = ImageTk.PhotoImage(resized_image)

        title=Label(self.root,text=" BLW Employee Detail for inventory system"
        ,image=self.icon_title,compound=LEFT,font=("times new roman",52,"bold"),bg='#010c48',fg="white",anchor='w',padx=20).place(x=0,y=0,relwidth=1,height=170)

        
        

        # ======= Back Button =======
        back_image = PhotoImage(file="images/Back.png")  # Update path as needed
        back_button = Button(self.root, image=back_image, bd=0, cursor="hand2", bg="white", command=self.back_to_dashboard)
        back_button.image = back_image  # Keep reference to avoid garbage collection
        back_button.place(x=10, y=180)

        

        # ====== Variables ======
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.var_emp_id = StringVar()
        self.var_name = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_email = StringVar()
        self.var_pass = StringVar()
        self.var_utype = StringVar()
        self.var_post = StringVar()

        # ====== Search Frame ======
        searchFrame = LabelFrame(self.root, text="Search Employee", bg="white")
        searchFrame.place(x=250, y=170, width=600, height=70)

        cmb_search = ttk.Combobox(searchFrame, textvariable=self.var_searchby,
                                  values=("Select", "Email", "Name", "Contact"),
                                  state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        txt_search = Entry(searchFrame, textvariable=self.var_searchtxt, font=("goudy old style", 15),
                           bg="lightyellow").place(x=200, y=10)
        btn_search = Button(searchFrame, text="Search", command=self.search,
                            font=("goudy old style", 15),bg='#0f4d7d' , fg="white", cursor="hand2")
        btn_search.place(x=410, y=10, width=150, height=30)

       
        # ====== Form Fields ======
        Label(self.root, text="Emp ID", font=("goudy old style", 15), bg="white").place(x=50, y=250)
        Label(self.root, text="Gender", font=("goudy old style", 15), bg="white").place(x=350, y=250)
        Label(self.root, text="Contact", font=("goudy old style", 15), bg="white").place(x=750, y=250)

        Entry(self.root, textvariable=self.var_emp_id, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=250, width=180)
        cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
                                  values=("Select", "Male", "Female", "Others"),
                                  state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_gender.place(x=500, y=250, width=180)
        cmb_gender.current(0)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=850, y=250, width=180)

        Label(self.root, text="Name", font=("goudy old style", 15), bg="white").place(x=50, y=300)
        Label(self.root, text="D.O.B", font=("goudy old style", 15), bg="white").place(x=350, y=300)
        Label(self.root, text="D.O.J", font=("goudy old style", 15), bg="white").place(x=750, y=300)

        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=300, width=180)
        Entry(self.root, textvariable=self.var_dob, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=300, width=180)
        Entry(self.root, textvariable=self.var_doj, font=("goudy old style", 15), bg="lightyellow").place(x=850, y=300, width=180)

        Label(self.root, text="Email", font=("goudy old style", 15), bg="white").place(x=50, y=350)
        Label(self.root, text="Password", font=("goudy old style", 15), bg="white").place(x=400, y=350)
        Label(self.root, text="User Type", font=("goudy old style", 15), bg="white").place(x=800, y=350)

        Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=350, width=180)
        Entry(self.root, textvariable=self.var_pass, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=350, width=180)

        cmb_utype = ttk.Combobox(self.root, textvariable=self.var_utype,
                                 values=("Select", "Admin", "Employee"),
                                 state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_utype.place(x=900, y=350, width=180)
        cmb_utype.current(0)

        Label(self.root, text="Address", font=("goudy old style", 15), bg="white").place(x=50, y=410)
        Label(self.root, text="Post", font=("goudy old style", 15), bg="white").place(x=500, y=410)

        self.txt_adres = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_adres.place(x=150, y=410, width=300, height=60)

        Entry(self.root, textvariable=self.var_post, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=420, width=180)

        # ====== Buttons ======
        Button(self.root, text="Save", command=self.add, font=("goudy old style", 15),
               bg='#0f4d7d', fg="white", cursor="hand2").place(x=500, y=460, width=110, height=35)
        Button(self.root, text="Update", command=self.update, font=("goudy old style", 15),
               bg='#0f4d7d', fg="white", cursor="hand2").place(x=620, y=460, width=110, height=35)
        Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15),
               bg='#0f4d7d', fg="white", cursor="hand2").place(x=740, y=460, width=110, height=35)
        Button(self.root, text="Clear", command=self.clear, font=("goudy old style", 15),
               bg='#0f4d7d', fg="white", cursor="hand2").place(x=860, y=460, width=110, height=35)

        # ====== Table ======
        emp_frame = Frame(self.root, bd=3, relief=RIDGE)
        emp_frame.place(x=0, y=500, relwidth=1, height=275)

        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)
        scrolly = Scrollbar(emp_frame, orient=VERTICAL)

        self.employeetable = ttk.Treeview(emp_frame,
                                          columns=("eid", "name", "email", "gender", "contact", "dob",
                                                   "doj", "pass", "utype", "adress", "post"),
                                          yscrollcommand=scrolly.set,
                                          xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.employeetable.xview)
        scrolly.config(command=self.employeetable.yview)

        for col in self.employeetable["columns"]:
            self.employeetable.heading(col, text=col.upper())
            self.employeetable.column(col, width=100)

        self.employeetable["show"] = "headings"
        self.employeetable.pack(fill=BOTH, expand=1)
        self.employeetable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    def add(self):
        try:
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            if self.var_emp_id.get() == "":
                messagebox.showerror("Error", "Employee ID is required", parent=self.root)
                return

            cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
            if cur.fetchone():
                messagebox.showerror("Error", "Employee ID already exists", parent=self.root)
            else:
                cur.execute("""INSERT INTO Employee(eid,name,email,gender,contact,dob,doj,pass,utype,adress,post)
                            VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
                            (self.var_emp_id.get(), self.var_name.get(), self.var_email.get(),
                             self.var_gender.get(), self.var_contact.get(), self.var_dob.get(),
                             self.var_doj.get(), self.var_pass.get(), self.var_utype.get(),
                             self.txt_adres.get("1.0", END), self.var_post.get()))
                con.commit()
                messagebox.showinfo("Success", "Employee Added", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)

    def show(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM employee")
            rows = cur.fetchall()
            self.employeetable.delete(*self.employeetable.get_children())
            for row in rows:
                self.employeetable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        f = self.employeetable.focus()
        content = self.employeetable.item(f)
        row = content['values']
        if row:
            self.var_emp_id.set(row[0])
            self.var_name.set(row[1])
            self.var_email.set(row[2])
            self.var_gender.set(row[3])
            self.var_contact.set(row[4])
            self.var_dob.set(row[5])
            self.var_doj.set(row[6])
            self.var_pass.set(row[7])
            self.var_utype.set(row[8])
            self.txt_adres.delete("1.0", END)
            self.txt_adres.insert(END, row[9])
            self.var_post.set(row[10])

    def update(self):
        try:
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            if self.var_emp_id.get() == "":
                messagebox.showerror("Error", "Employee ID is required", parent=self.root)
                return
            cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
            if not cur.fetchone():
                messagebox.showerror("Error", "Employee not found", parent=self.root)
            else:
                cur.execute("""UPDATE Employee SET name=?,email=?,gender=?,contact=?,dob=?,doj=?,pass=?,utype=?,adress=?,post=?
                            WHERE eid=?""",
                            (self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                             self.var_contact.get(), self.var_dob.get(), self.var_doj.get(),
                             self.var_pass.get(), self.var_utype.get(),
                             self.txt_adres.get("1.0", END), self.var_post.get(), self.var_emp_id.get()))
                con.commit()
                messagebox.showinfo("Success", "Employee Updated", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)

    def delete(self):
        try:
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            if self.var_emp_id.get() == "":
                messagebox.showerror("Error", "Employee ID is required", parent=self.root)
                return
            cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
            if not cur.fetchone():
                messagebox.showerror("Error", "Employee not found", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Are you sure to delete?", parent=self.root)
                if op:
                    cur.execute("DELETE FROM Employee WHERE eid=?", (self.var_emp_id.get(),))
                    con.commit()
                    messagebox.showinfo("Delete", "Employee Deleted", parent=self.root)
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)

    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Select")
        self.var_post.set("")
        self.txt_adres.delete("1.0", END)
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()

    def search(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_searchby.get() == "Select":
                messagebox.showerror("Error", "Select Search By option", parent=self.root)
            elif self.var_searchtxt.get() == "":
                messagebox.showerror("Error", "Enter search text", parent=self.root)
            else:
                query = f"SELECT * FROM employee WHERE {self.var_searchby.get()} LIKE ?"
                cur.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                rows = cur.fetchall()
                if rows:
                    self.employeetable.delete(*self.employeetable.get_children())
                    for row in rows:
                        self.employeetable.insert('', END, values=row)
                else:
                    messagebox.showinfo("No Result", "No matching employee found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error: {str(ex)}", parent=self.root)

    # def back_to_dashboard(self):
    #         self.root.destroy()
    #         import dashboard  # or your main file name
    #         root = Tk()
    #         obj = dashboard.IMS(root)
    #         root.mainloop()


    def back_to_dashboard(self):
        self.root.withdraw()  # current window hide kar do (destroy mat karo)
        import dashboard
        new_win = Toplevel()  # new window dashboard ke liye
        obj = dashboard.IMS(new_win)





if __name__ == "__main__":
    root = Tk()
    obj = employeeClass(root)
    root.mainloop()
