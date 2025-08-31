import sqlite3
from sqlite3.dbapi2 import Error
from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk,messagebox
import os
class salesClass:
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
        

        self.bill_list=[]
        self.var_invoice=StringVar()

        
        ###########title######
        lbl_title=Label(self.root,text="View Bills",font=("goudy old style ",30),bg='#0f4d7d',fg="white",bd=3,relief=RIDGE).pack(side=TOP,fill=X,padx=0,pady=170)

         # ======= Back Button =======
        back_image = PhotoImage(file="images/Back.png")  # Update path as needed
        back_button = Button(self.root, image=back_image, bd=0, cursor="hand2", bg="white", command=self.back_to_dashboard)
        back_button.image = back_image  # Keep reference to avoid garbage collection
        back_button.place(x=10, y=180)
        
        lbl_invoice=Label(self.root,text="Invoice no.",font=("times new roman",20),bg="white").place(x=50,y=250)
        txt_invoice=Entry(self.root,textvariable=self.var_invoice,font=("times new roman",25),bg="white").place(x=200,y=250,width=180,height=40)
        

        btn_search=Button(self.root,text="Search",command=self.search,font=("times new roman",15,"bold"), bg='#0f4d7d',fg="white",cursor="hand2").place(x=400,y=250,width=120,height=40)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman",15,"bold"),bg='#0f4d7d',fg="white",cursor="hand2").place(x=550,y=250,width=120,height=40)
        
##############ALLOTMENT LIST ################
        allotment_frame=Frame(self.root,bd=3,relief=RIDGE)
        allotment_frame.place(x=100,y=350,width=270,height=420)

        

        scrolly=Scrollbar(allotment_frame,orient=VERTICAL)
        self.allotment_List=Listbox(allotment_frame,font=("goudy old style",15),bg="white",yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.allotment_List.yview)
        self.allotment_List.pack(fill=BOTH,expand=1)
        self.allotment_List.bind("<ButtonRelease-1>",self.get_data)
######################BILLING / RECORD AREA##############
        bill_frame=Frame(self.root,bd=3,relief=RIDGE)
        bill_frame.place(x=400,y=350,width=410,height=420)
        
        lbl_title=Label(bill_frame,text="Allotments Bill Area",font=("goudy old style ",20),bg="orange").pack(side=TOP,fill=X)
        

        
        scrolly2=Scrollbar(bill_frame,orient=VERTICAL)
        self.bill_area=Text(bill_frame,bg="lightyellow",yscrollcommand=scrolly2.set)
        scrolly2.pack(side=RIGHT,fill=Y)
        scrolly2.config(command=self.allotment_List.yview)
        self.bill_area.pack(fill=BOTH,expand=1)

       #####################Image############
        self.bill_photo=Image.open("images/cat2.jpg")
        # from PIL import Image
        import PIL.Image
        self.bill_photo = self.bill_photo.resize((600, 600), Image.Resampling.LANCZOS)
        self.bill_photo=ImageTk.PhotoImage(self.bill_photo) 


        lbl_image=Label(self.root,image=self.bill_photo,bd=0)
        lbl_image.place(x=950,y=250)

        self.show()
 ######################################      
    def show(self):
        del self.bill_list[:]
        self.allotment_List.delete(0,END)
        for i in os.listdir('bill'):
            if i.split('.')[-1]=='txt':
                self.allotment_List.insert(END,i)
                self.bill_list.append(i.split('.')[0])


    def get_data(self,ev):
        index_=self.allotment_List.curselection()
        file_name=self.allotment_List.get(index_)
        #print(file_name)
        self.bill_area.delete('1.0',END)
        fp=open(f'bill/{file_name}','r')
        for i in fp:
            self.bill_area.insert(END,i)
        fp.close()

    def search(self):
        if self.var_invoice.get()=="":
            messagebox.showerror("Error" , "Invoice no. shoud be required",parent=self.root)
        else:
            if self.var_invoice.get() in self.bill_list:
                fp=open(f'bill/{self.var_invoice.get()}.txt','r')
                self.bill_area.delete('1.0',END)
                for i in fp:
                    self.bill_area.insert(END,i)
                fp.close()
            else:
                messagebox.showerror("Error", "Invalid Invoice no.",parent=self.root)

    def clear(self):
        self.show()
        self.bill_area.delete('1.0',END)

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

if __name__=="__main__":
    root=Tk()
    obj=salesClass(root)
    root.mainloop()