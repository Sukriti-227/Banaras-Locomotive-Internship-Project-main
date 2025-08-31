import sqlite3
from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk,messagebox
class categoryClass:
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
        

        #########variable#####
        self.var_cat_id=StringVar()
        self.var_name=StringVar()

        ###########title######
        lbl_title=Label(self.root,text="Manage Product Category",font=("goudy old style ",30),bg="#4d636d",fg="white",bd=3,relief=RIDGE).pack(side=TOP,fill=X,padx=0,pady=168)

        # ======= Back Button =======
        back_image = PhotoImage(file="images/Back.png")  # Update path as needed
        back_button = Button(self.root, image=back_image, bd=0, cursor="hand2", bg="white", command=self.back_to_dashboard)
        back_button.image = back_image  # Keep reference to avoid garbage collection
        back_button.place(x=10, y=180)
 
        lbl_name=Label(self.root,text="Enter Category Name",font=("goudy old style ",30),bg="white").place(x=25,y=250)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("goudy old style ",25),bg="lightyellow").place(x=430,y=250,width=300)
        
        btn_add=Button(self.root,text="ADD",command=self.add,font=("goudy old style ",15),bg='#010c48',fg="white",cursor="hand2").place(x=750,y=250,width=150,height=40)
        btn_del=Button(self.root,text="Delete",command=self.delete,font=("goudy old style ",15),bg='#010c48',fg="white",cursor="hand2").place(x=930,y=250,width=150,height=40)


        ####catogory details############
        cat_frame=Frame(self.root,bd=3,relief=RIDGE)
        cat_frame.place(x=220,y=350,width=570,height=430)

        scrolly=Scrollbar(cat_frame,orient=VERTICAL)
        scrollx=Scrollbar(cat_frame,orient=HORIZONTAL)


        self.category_table=ttk.Treeview(cat_frame,columns=("cid","name"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.category_table.xview)
        scrolly.config(command=self.category_table.yview)

        self.category_table.heading("cid",text="C. ID")
        self.category_table.heading("name",text="NAME")
        self.category_table["show"]="headings"


        self.category_table.column("cid",width=90)
        self.category_table.column("name",width=100)
        self.category_table.pack(fill=BOTH,expand=1)
        self.category_table.bind("<ButtonRelease-1> ",self.get_data)
        
        ########3images##
        self.im1=Image.open("images/IT Category management.jpg")
        
        self.im1 = self.im1.resize((500, 500), Image.Resampling.LANCZOS)

        self.im1=ImageTk.PhotoImage(self.im1)

        self.lbl_im1=Label(self.root,image=self.im1,bd=2,relief=RAISED)
        self.lbl_im1.place(x=950,y=290)

       

        self.show()


###################functions######
    def add(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_name.get()=="" :
                messagebox.showerror("Error","Category Must be required",parent=self.root)
            else:
                cur.execute("Select * from supplier where name=?",(self.var_name.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Category already present,try different",parent=self.root)
                else:
                    cur.execute("Insert into category(name)values(?)",(self.var_name.get(),))
                    con.commit()
                    messagebox.showinfo("Success","Category Added Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)

    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("Select * from category")
            rows=cur.fetchall()
            self.category_table.delete(*self.category_table.get_children())
            for row in rows:
                self.category_table.insert('',END,values=row)

        except Exception as ex:
                messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)

    def get_data(self,ev):

        f=self.category_table.focus()
        content=(self.category_table.item(f))
        row=content['values']
        #print(row)
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])


    def delete(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_cat_id.get()=="" :
                messagebox.showerror("Error","Please select category from the list",parent=self.root)
            else:
                cur.execute("Select * from category where cid=?",(self.var_cat_id.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Error,please try again ",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from category where cid=?",(self.var_cat_id.get(),))
                        con.commit()
                    messagebox.showinfo("Delete","Category Deleted Succesfully",parent=self.root)
                    self.show()
                    self.var_cat_id.set("")
                    self.var_name.set("")


        except Exception as ex:
            messagebox.showerror("Error",f"Error due to: {str(ex)}",parent=self.root)

    def back_to_dashboard(self):
        self.root.withdraw()  # current window hide kar do (destroy mat karo)
        import dashboard
        new_win = Toplevel()  # new window dashboard ke liye
        obj = dashboard.IMS(new_win)

if __name__=="__main__":
    root=Tk()
    obj=categoryClass(root)
    root.mainloop()



