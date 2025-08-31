import sqlite3
from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk,messagebox
class supplierClass:
    def __init__(self,root):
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

        # ======= Back Button =======
        back_image = PhotoImage(file="images/Back.png")  # Update path as needed
        back_button = Button(self.root, image=back_image, bd=0, cursor="hand2", bg="white", command=self.back_to_dashboard)
        back_button.image = back_image  # Keep reference to avoid garbage collection
        back_button.place(x=10, y=180)


        #============
        #ALL VARIABLES===
        self.var_searchby=StringVar()
        self.var_searchtxt=StringVar()
        self.var_sup_invoice=StringVar()
        self.var_name=StringVar()
        self.var_contact=StringVar()

        #===========searchFrame============
        
        #==========OPTIONS==========
        lbl_search=Label(self.root,text="Invoice No.",bg="white",font=("Times new roman",25))
        lbl_search.place(x=770,y=280)
        

        txt_search=Entry(self.root,textvariable=self.var_searchtxt,font=("goudy old style",15),bg="lightyellow").place(x=1000,y=280,width=180,height=40)
        btn_search=Button(self.root,text="Search",command=self.search,font=("Times new roman",25),bg='#0f4d7d',fg="white",cursor="hand2").place(x=1300,y=280,width=150,height=45)

        ###=====title==
        title=Label(self.root,text="Supplier Details",font=("goudy old style",40,"bold"),bg='#0f4d7d',fg="white").place(x=0,y=170,width=1700,height=70)

         # ======= Back Button =======
        back_image = PhotoImage(file="images/Back.png")  # Update path as needed
        back_button = Button(self.root, image=back_image, bd=0, cursor="hand2", bg="white", command=self.back_to_dashboard)
        back_button.image = back_image  # Keep reference to avoid garbage collection
        back_button.place(x=10, y=180)

        
        

        #==========content====

        ###row1==========
        lbl_supplier_invoice=Label(self.root,text="Invoice No.",font=("Times new roman",25),bg="WHITE").place(x=50,y=300)
        txt_supplier_invoice=Entry(self.root,textvariable=self.var_sup_invoice,font=("goudy old style",15),bg="lightyellow").place(x=250,y=300,width=400,height=40)
       
        #=====row2=====
        lbl_name=Label(self.root,text="Name:",font=("Times new roman",25),bg="white").place(x=50,y=400)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("goudy old style",15),bg="lightyellow").place(x=250,y=400,width=400,height=40)
        
        #=====row3=====
        lbl_contact=Label(self.root,text="Contact :",font=("Times new roman",25),bg="white").place(x=50,y=480)
        txt_contact=Entry(self.root,textvariable=self.var_contact,font=("goudy old style",15),bg="lightyellow").place(x=250,y=480,width=400,height=40)
        

        #=====row4============================================
        lbl_adress=Label(self.root,text="Description",font=("Times new roman",25),bg="white").place(x=50,y=600)
        self.txt_desc=Text(self.root,font=("goudy old style",15),bg="lightyellow")
        self.txt_desc.place(x=230,y=550,width=470,height=120)
        

        #####======buttons=======

        btn_add=Button(self.root,text="Save",command=self.add,font=("Times new roman",25),bg='#0f4d7d',fg="white",cursor="hand2").place(x=180,y=700,width=110,height=45)
        btn_update=Button(self.root,text="Update",command=self.update,font=("Times new roman",25),bg='#0f4d7d',fg="white",cursor="hand2").place(x=300,y=700,width=110,height=45)
        btn_delete=Button(self.root,text="Delete",command=self.delete,font=("Times new roman",25),bg='#0f4d7d',fg="white",cursor="hand2").place(x=420,y=700,width=110,height=45)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("Times new roman",25),bg='#0f4d7d',fg="white",cursor="hand2").place(x=540,y=700,width=110,height=45)



        #######Employee Details==========

        emp_frame=Frame(self.root,bd=3,relief=RIDGE)
        emp_frame.place(x=750,y=350,width=750,height=430)

        scrolly=Scrollbar(emp_frame,orient=VERTICAL)
        scrollx=Scrollbar(emp_frame,orient=HORIZONTAL)


        self.supplierTable=ttk.Treeview(emp_frame,columns=("invoice","name","contact","desc"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.supplierTable.xview)
        scrolly.config(command=self.supplierTable.yview)

        self.supplierTable.heading("invoice",text="Invoice No.")
        self.supplierTable.heading("name",text="NAME")
        self.supplierTable.heading("contact",text="Contact")
        self.supplierTable.heading("desc",text="Description")
        self.supplierTable["show"]="headings"
       
        self.supplierTable.column("invoice",width=90)
        self.supplierTable.column("name",width=100)
        self.supplierTable.column("contact",width=100)
        self.supplierTable.column("desc",width=100)
        self.supplierTable.pack(fill=BOTH,expand=1)
        self.supplierTable.bind("<ButtonRelease-1> ",self.get_data)

        self.show()
    
        
####################======================================================================================
    def add(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="" :
                messagebox.showerror("Error","Invoice Must be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where invoice=?",(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Invoice no. already assinged,try different",parent=self.root)
                else:
                    cur.execute("Insert into supplier(invoice,name,contact,desc)values(?,?,?,?)",(
                                                self.var_sup_invoice.get(),
                                                self.var_name.get(),
                                                self.var_contact.get(),
                                                self.txt_desc.get('1.0',END),
                                                

                    ))
                    con.commit()
                    messagebox.showinfo("Success","Supplier Added Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)


        
        


    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("Select * from supplier")
            rows=cur.fetchall()
            self.supplierTable.delete(*self.supplierTable.get_children())
            for row in rows:
                self.supplierTable.insert('',END,values=row)

        except Exception as ex:
                messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)


    def get_data(self,ev):

        f=self.supplierTable.focus()
        content=(self.supplierTable.item(f))
        row=content['values']
        #print(row)
        self.var_sup_invoice.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.txt_desc.delete('1.0',END),
        self.txt_desc.insert(END,row[3]),



    
    def update(self):
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            try:
                if self.var_sup_invoice.get() == "":
                    messagebox.showerror("Error", "Invoice no. Must be required", parent=self.root)
                else:
                    cur.execute("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),))
                    row = cur.fetchone()
                    if row is None:
                        messagebox.showerror("Error", "Invalid Invoice no.", parent=self.root)
                    else:
                        cur.execute("UPDATE supplier SET name=?, contact=?, desc=? WHERE invoice=?", (
                            self.var_name.get(),
                            self.var_contact.get(),
                            self.txt_desc.get('1.0', END),
                            self.var_sup_invoice.get()
                        ))
                        con.commit()
                        messagebox.showinfo("Success", "Supplier Updated Successfully", parent=self.root)
                        self.show()
            except Exception as ex:
                messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)



    def delete(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="" :
                messagebox.showerror("Error","Invoice no. Must be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where invoice=?",(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Invoice no. ",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from supplier where invoice=?",(self.var_sup_invoice.get(),))
                        con.commit()
                    messagebox.showinfo("Delete","Supplier Deleted Succesfully",parent=self.root)
                    self.clear()


        except Exception as ex:
            messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)  

    def clear(self):
        
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.txt_desc.delete('1.0',END)
        self.var_searchtxt.set("")
        self.show()

    def search(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Invoice no. should be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where invoice=?",(self.var_searchtxt.get(),))
                row=cur.fetchone()
                if row!=0:
                    self.supplierTable.delete(*self.supplierTable.get_children())
                    self.supplierTable.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)

        except Exception as ex:
                messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)

    

    def back_to_dashboard(self):
        self.root.withdraw()  # current window hide kar do (destroy mat karo)
        import dashboard
        new_win = Toplevel()  # new window dashboard ke liye
        obj = dashboard.IMS(new_win)



if __name__=="__main__":
    root=Tk()
    obj=supplierClass(root)
    root.mainloop()