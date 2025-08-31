import sqlite3
from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox

class productClass:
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

        title=Label(self.root,text=" BLW Inventory Management System",image=self.icon_title,compound=LEFT,font=("times new roman",53,"bold"),bg='#010c48',fg="white",anchor='w',padx=20).place(x=0,y=0,relwidth=1,height=170)
        # Variables
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.var_pid = StringVar()  # Added missing var_pid
        self.var_cat = StringVar()
        self.var_sup = StringVar()
        self.cat_list = []
        self.sup_list = []
        self.fetch_cat_sup()
        self.var_name = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_status = StringVar()

        # UI Setup
        product_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        product_frame.place(x=10, y=220, width=600, height=550)

        title = Label(product_frame, text="Manage Product Details", font=("goudy old style", 18), bg="#0f4d7d", fg="white").pack(side=TOP, fill=X)
        

         # ======= Back Button =======
        back_image = PhotoImage(file="images/Back.png")  # Update path as needed
        back_button = Button(self.root, image=back_image, bd=0, cursor="hand2", bg="white", command=self.back_to_dashboard)
        back_button.image = back_image  # Keep reference to avoid garbage collection
        back_button.place(x=10, y=180)

        
        # Labels
        Label(product_frame, text="Category", font=("Times new roman", 20,"bold"), bg="white").place(x=30, y=60)
        Label(product_frame, text="Supplier", font=("Times new roman", 20,"bold"), bg="white").place(x=30, y=130)
        Label(product_frame, text="Name", font=("Times new roman", 20,"bold"), bg="white").place(x=30, y=190)
        Label(product_frame, text="Price", font=("Times new roman", 20,"bold"), bg="white").place(x=30, y=250)
        Label(product_frame, text="Quantity", font=("Times new roman", 20,"bold"), bg="white").place(x=30, y=300)
        Label(product_frame, text="Status", font=("Times new roman", 20,"bold"), bg="white").place(x=30, y=350)

        # Comboboxes & Entry widgets
        self.cmb_cat = ttk.Combobox(product_frame, textvariable=self.var_cat, values=self.cat_list, state='readonly', justify=CENTER, font=("Times new roman", 20,"bold"))
        self.cmb_cat.place(x=170, y=60, width=300)
        self.cmb_cat.current(0)

        self.cmb_sup = ttk.Combobox(product_frame, textvariable=self.var_sup, values=self.sup_list, state='readonly', justify=CENTER, font=("Times new roman", 20,"bold"))
        self.cmb_sup.place(x=170, y=130, width=300)
        self.cmb_sup.current(0)

        Entry(product_frame, textvariable=self.var_name, font=("Times new roman", 20,"bold"), bg="lightyellow").place(x=170, y=190, width=300)
        Entry(product_frame, textvariable=self.var_price, font=("Times new roman", 20,"bold"), bg="lightyellow").place(x=170, y=250, width=300)
        Entry(product_frame, textvariable=self.var_qty, font=("Times new roman", 20,"bold"), bg="lightyellow").place(x=170, y=300, width=300)

        self.cmb_status = ttk.Combobox(product_frame, textvariable=self.var_status, values=("Active", "Inactive"), state='readonly', justify=CENTER, font=("Times new roman", 20,"bold"))
        self.cmb_status.place(x=170, y=350, width=300)
        self.cmb_status.current(0)

        # Buttons
        Button(product_frame, text="Save", command=self.add, font=("times new roman", 15),bg='#0f4d7d', fg="white", cursor="hand2").place(x=15, y=450, width=100, height=40)
        Button(product_frame, text="Update", command=self.update, font=("times new roman", 15) ,bg='#0f4d7d', fg="white", cursor="hand2").place(x=130, y=450, width=100, height=40)
        Button(product_frame, text="Delete", command=self.delete, font=("times new roman", 15) ,bg="#0f4d7d", fg="white", cursor="hand2").place(x=250, y=450, width=100, height=40)
        Button(product_frame, text="Clear", command=self.clear, font=("times new roman", 15) ,bg='#0f4d7d', fg="white", cursor="hand2").place(x=360, y=450, width=100, height=40)

        # Search Frame
        searchFrame = LabelFrame(self.root, text="Search Product", bg="white")
        searchFrame.place(x=700, y=210, width=750, height=85)

        self.cmb_search = ttk.Combobox(searchFrame, textvariable=self.var_searchby, values=("Select", "Category", "Supplier", "Name"), state='readonly', justify=CENTER, font=("Times new roman", 20,"bold"))
        self.cmb_search.place(x=10, y=10, width=180)
        self.cmb_search.current(0)

        Entry(searchFrame, textvariable=self.var_searchtxt, font=("Times new roman", 20), bg="lightyellow").place(x=250, y=10)
        Button(searchFrame, text="Search", command=self.search, font=("Times new roman", 20) ,bg='#0f4d7d', fg="white", cursor="hand2").place(x=550, y=9, width=150, height=45)

        # Product Details Frame
        p_frame = Frame(self.root, bd=3, relief=RIDGE)
        p_frame.place(x=700, y=300, width=750, height=470)

        scrolly = Scrollbar(p_frame, orient=VERTICAL)
        scrollx = Scrollbar(p_frame, orient=HORIZONTAL)

        self.product_table = ttk.Treeview(p_frame, columns=("pid",  "Supplier","Category", "Name", "Price", "qty", "Status"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.product_table.xview)
        scrolly.config(command=self.product_table.yview)

        self.product_table.heading("pid", text="P ID")
        
        self.product_table.heading("Supplier", text="Supplier")
        self.product_table.heading("Category", text="Category")
        self.product_table.heading("Name", text="Name")
        self.product_table.heading("Price", text="Price")
        self.product_table.heading("qty", text="Qty")
        self.product_table.heading("Status", text="Status")

        self.product_table["show"] = "headings"

        self.product_table.column("pid", width=90)
        self.product_table.column("Supplier", width=100)
        self.product_table.column("Category", width=100)
       
        self.product_table.column("Name", width=100)
        self.product_table.column("Price", width=100)
        self.product_table.column("qty", width=100)
        self.product_table.column("Status", width=100)
        self.product_table.pack(fill=BOTH, expand=1)
        
        self.product_table.bind("<ButtonRelease-1>", self.get_data)  # fixed event string

        self.show()

    def fetch_cat_sup(self):
        self.cat_list.append("Empty")
        self.sup_list.append("Empty")
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            cur.execute("Select name from category")
            cat = cur.fetchall()
            if len(cat) > 0:
                del self.cat_list[:]
                self.cat_list.append("Select")
                for i in cat:
                    self.cat_list.append(i[0])

            cur.execute("Select name from supplier")
            sup = cur.fetchall()
            if len(sup) > 0:
                del self.sup_list[:]
                self.sup_list.append("Select")
                for i in sup:
                    self.sup_list.append(i[0])
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def add(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_cat.get() in ("Select", "Empty") or self.var_sup.get() in ("Select", "Empty") or self.var_name.get() == "":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
            else:
                cur.execute("Select * from product where name=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Error", "Product already present, try different", parent=self.root)
                else:
                    cur.execute("Insert into product(Category, Supplier, Name, Price, qty, Status) values (?, ?, ?, ?, ?, ?)", (
                        self.var_cat.get(),
                        self.var_sup.get(),
                        self.var_name.get(),
                        self.var_price.get(),
                        self.var_qty.get(),
                        self.var_status.get(),
                    ))
                    con.commit()
                    messagebox.showinfo("Success", "Product Added Successfully", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def show(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            cur.execute("Select * from product")
            rows = cur.fetchall()
            self.product_table.delete(*self.product_table.get_children())
            for row in rows:
                self.product_table.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        f = self.product_table.focus()
        content = (self.product_table.item(f))
        row = content['values']
        if row:
            self.var_pid.set(row[0])
            self.var_sup.set(row[1])
            self.var_cat.set(row[2])
            
            self.var_name.set(row[3])
            self.var_price.set(row[4])
            self.var_qty.set(row[5])
            self.var_status.set(row[6])

    def update(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_pid.get() == "":
                messagebox.showerror("Error", "Please select product from list", parent=self.root)
            else:
                cur.execute("Select * from product where pid=?", (self.var_pid.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Invalid Product ID", parent=self.root)
                else:
                    cur.execute("Update product set Category=?, Supplier=?, Name=?, Price=?, qty=?, Status=? where pid=?", (
                        self.var_cat.get(),
                        self.var_sup.get(),
                        self.var_name.get(),
                        self.var_price.get(),
                        self.var_qty.get(),
                        self.var_status.get(),
                        self.var_pid.get()
                    ))
                    con.commit()
                    messagebox.showinfo("Success", "Product Updated Successfully", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def delete(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_pid.get() == "":
                messagebox.showerror("Error", "Select product from list", parent=self.root)
            else:
                cur.execute("Select * from product where pid=?", (self.var_pid.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Invalid Product", parent=self.root)
                else:
                    op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                    if op:
                        cur.execute("delete from product where pid=?", (self.var_pid.get(),))
                        con.commit()
                        messagebox.showinfo("Delete", "Product Deleted Successfully", parent=self.root)
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def clear(self):
        self.var_cat.set("Select")
        self.var_sup.set("Select")
        self.var_name.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_status.set("Active")
        self.var_pid.set("")  # Fixed: reset var_pid
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()

    def search(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_searchby.get() == "Select":
                messagebox.showerror("Error", "Select search By Option", parent=self.root)
            elif self.var_searchtxt.get() == "":
                messagebox.showerror("Error", "Search input should be required", parent=self.root)
            else:
                # Fix spacing & use parameterized query to prevent SQL injection
                query = f"SELECT * FROM product WHERE {self.var_searchby.get()} LIKE ?"
                cur.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                rows = cur.fetchall()
                if len(rows) != 0:
                    self.product_table.delete(*self.product_table.get_children())
                    for row in rows:
                        self.product_table.insert('', END, values=row)
                else:
                    messagebox.showerror("Error", "No record found!!!", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

        
    def back_to_dashboard(self):
        self.root.withdraw()  # current window hide kar do (destroy mat karo)
        import dashboard
        new_win = Toplevel()  # new window dashboard ke liye
        obj = dashboard.IMS(new_win)


if __name__ == "__main__":
    root = Tk()
    obj = productClass(root)
    root.mainloop()
