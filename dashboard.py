from tkinter import*
from PIL import Image,ImageTk,ImageFilter
import sqlite3
import time
import  os
from tkinter import messagebox
from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productClass
from sales import salesClass
from Exit import confirm_exit


class IMS:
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
        
        #------btn_logout--------
        btn_logout=Button(self.root,text="Logout",command=self.logout,font=("times new roman",20,"bold"),bg="white",cursor="hand2").place(x=1405,y=62,height=70,width=120)
        
        #========clock========
        self.lbl_clock=Label(self.root,text="Welcome Admin\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS",font=("times new roman",25),bg='#4d636d',fg="white")
        self.lbl_clock.place(x=0,y=170,relwidth=1,height=70,width=50)

        #==========left Menu===========
        self.MenuLogo=Image.open("images/Inventory.png")
        self.MenuLogo = self.MenuLogo.resize((200, 200), Image.Resampling.LANCZOS)

        self.MenuLogo=ImageTk.PhotoImage(self.MenuLogo)
        LeftMenu=Frame(self.root,bd=2,relief=RIDGE,bg="blue")
        LeftMenu.place(x=0,y=238,width=220,height=550)
        lbl_menulogo=Label(LeftMenu,image=self.MenuLogo)
        lbl_menulogo.pack(side=TOP,fill=X)

        #=======LEFT mENU BUTTONS===========
        
        self.icon_employee=PhotoImage(file="images/employee.png")
        self.icon_supplier=PhotoImage(file="images/supplier.png")
        self.icon_category=PhotoImage(file="images/categorization.png")
        self.icon_product=PhotoImage(file="images/product.png")
        self.icon_sales=PhotoImage(file="images/sales.png")
        self.icon_exit=PhotoImage(file="images/exit.png")
        

        lbl_menu=Button(LeftMenu,text="Menu",font=("times new roman",20),bg='#009688',cursor="hand2").pack(side=TOP,fill=X)
        btn_employee=Button(LeftMenu,text="Employee",command=self.employee,image=self.icon_employee,compound=LEFT,padx=5,anchor="w",font=("times new roman",18,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_supplier=Button(LeftMenu,text="Supplier",command=self.supplier,image=self.icon_supplier,compound=LEFT,padx=5,anchor="w",font=("times new roman",18,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_category=Button(LeftMenu,text="Category",command=self.category,image=self.icon_category,compound=LEFT,padx=5,anchor="w",font=("times new roman",18,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_product=Button(LeftMenu,text="Products",command=self.product,image=self.icon_product,compound=LEFT,padx=5,anchor="w",font=("times new roman",18,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_sales=Button(LeftMenu,text="Sales",command=self.sales,image=self.icon_sales,compound=LEFT,padx=5,anchor="w",font=("times new roman",19,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_exit=Button(LeftMenu,text="Exit",command=lambda:confirm_exit(root),image=self.icon_exit,compound=LEFT,padx=5,anchor="w",font=("times new roman",19,"bold"),bg="white",bd=3,cursor="hand2").pack(side=TOP,fill=X)

        #----------- content ----------------
        
        RightFrame=Frame(root) 
        RightFrame.place(x=220, y=240, width=1325, height=700)
        RightImage=Image.open(r'D:\DLW Project\image\Train.jpg')
        blurred_image =RightImage .filter(ImageFilter.GaussianBlur(radius=5))
        resized_image = blurred_image.resize((1325, 710))
        RightImage = ImageTk.PhotoImage(resized_image)
        RightLabel=Label(RightFrame,image=RightImage)
        RightLabel.place(x=0, y=0, relwidth=1, relheight=1)
        # Prevent image from being garbage collected
        RightLabel.image = RightImage

        emp_frame =Frame(RightFrame,bg='#2C3E50',bd=3,relief=RIDGE)
        emp_frame.place(x=170,y=90,height=170,width=280)
        self.Total_emp_icon=PhotoImage(file='images/employee2.png')
        self.Total_emp_icon_Label=Label(emp_frame,image=self.Total_emp_icon,bg='#2C3E50')
        self.Total_emp_icon_Label.pack()
        
        self.Total_emp_Label=Label(emp_frame,text="Total Employee",bg='#2C3E50',fg="white",font=('times new roman', 25, 'bold'))
        self.Total_emp_Label.pack()
        self.Total_emp_count_Label=Label(emp_frame,text="0",bg='#2C3E50',fg="white",font=('times new roman', 30, 'bold'))
        self.Total_emp_count_Label.pack()


        # Supplier count
        Supplier_frame =Frame(RightFrame,bg='#2C3E50',bd=3,relief=RIDGE)
        Supplier_frame.place(x=600,y=90,height=170,width=280)
        self.Total_Supplier_icon=PhotoImage(file='D:\\DLW Project\\image\\supplier (1).png')
        self.Total_Supplier_icon_Label=Label(Supplier_frame,image=self.Total_Supplier_icon,bg='#2C3E50')
        self.Total_Supplier_icon_Label.pack()
        self.Total_Supplier_Label=Label(Supplier_frame,text="Total Supplier",bg='#2C3E50',fg="white",font=('times new roman', 25, 'bold'))
        self.Total_Supplier_Label.pack()
        self.Total_Supplier_count_Label=Label(Supplier_frame,text="0",bg='#2C3E50',fg="white",font=('times new roman', 30, 'bold'))
        self.Total_Supplier_count_Label.pack()


        # Categories count
        Categories_frame =Frame(RightFrame,bg='#2C3E50',bd=3,relief=RIDGE)
        Categories_frame.place(x=1000,y=90,height=170,width=280)
        self.Total_Categories_icon=PhotoImage(file='D:\\DLW Project\\image\\CAtegory2.png')
        self.Total_Categories_icon_Label=Label(Categories_frame,image=self.Total_Categories_icon,bg='#2C3E50')
        self.Total_Categories_icon_Label.pack();
        self.Total_Categories_Label=Label(Categories_frame,text="Total Categories",bg='#2C3E50',fg="white",font=('times new roman', 25, 'bold'))
        self.Total_Categories_Label.pack();
        self.Total_Categories_count_Label=Label(Categories_frame,text="0",bg='#2C3E50',fg="white",font=('times new roman', 30, 'bold'))
        self.Total_Categories_count_Label.pack()


        
        # Product count
        Product_frame =Frame(RightFrame,bg='#2C3E50',bd=3,relief=RIDGE)
        Product_frame.place(x=400,y=270,height=170,width=280)
        self.Total_Product_icon=PhotoImage(file='D:\\DLW Project\\image\\products.png')
        self.Total_Product_icon_Label=Label(Product_frame,image=self.Total_Product_icon,bg='#2C3E50')
        self.Total_Product_icon_Label.pack();

        self.Total_Product_Label=Label(Product_frame,text="Total Product",bg='#2C3E50',fg="white",font=('times new roman', 25, 'bold'))
        self.Total_Product_Label.pack()

        self.Total_Product_count_Label=Label(Product_frame,text="0",bg='#2C3E50',fg="white",font=('times new roman', 30, 'bold'))
        self.Total_Product_count_Label.pack()


        # sales count
        sales_frame =Frame(RightFrame,bg='#2C3E50',bd=3,relief=RIDGE)
        sales_frame.place(x=800,y=270,height=170,width=280)
        self.Total_sales_icon=PhotoImage(file='D:\\DLW Project\\image\\sales (1).png')
        self.Total_sales_icon_Label=Label(sales_frame,image=self.Total_sales_icon,bg='#2C3E50')
        self.Total_sales_icon_Label.pack();

        self.Total_sales_Label=Label(sales_frame,text="Total sales",bg='#2C3E50',fg="white",font=('times new roman', 25, 'bold'))
        self.Total_sales_Label.pack()

        self.Total_sales_count_Label=Label(sales_frame,text="0",bg='#2C3E50',fg="white",font=('times new roman', 30, 'bold'))
        self.Total_sales_count_Label.pack()



        self.update_content()
#-------------- functions ----------------
    def employee(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=employeeClass(self.new_win)
    def supplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=supplierClass(self.new_win)
    def category(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=categoryClass(self.new_win)
    def product(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=productClass(self.new_win)
    def sales(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=salesClass(self.new_win)

    def update_content(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select * from product")
            product=cur.fetchall()
            self.Total_Product_count_Label.config(text=f" {str(len(product))} ")

            cur.execute("select * from category")
            category=cur.fetchall()
            self.Total_Categories_count_Label.config(text=f"{str(len(category))} ")

            cur.execute("select * from employee")
            employee=cur.fetchall()
            self.Total_emp_count_Label.config(text=f" {str(len(employee))} ")

            cur.execute("select * from supplier")
            supplier=cur.fetchall()
            self.Total_Supplier_count_Label.config(text=f" {str(len(supplier))} ")
            
            bill=len(os.listdir("bill"))
            self.Total_sales_count_Label.config(text=f" {str(bill)} ")

            time_=time.strftime("%I:%M:%S")
            date_=time.strftime("%d-%m-%Y")
            self.lbl_clock.config(text=f"Welcome to Inventory Management System\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
            self.lbl_clock.after(200,self.update_content)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

    def logout(self):
        self.root.destroy()
        os.system("python login.py")







if __name__=="__main__":
    root=Tk()
    obj=IMS(root)
    root.mainloop()