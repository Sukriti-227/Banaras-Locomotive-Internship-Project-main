from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import sqlite3
import os
import email_pass
import smtplib
import time

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("LOGIN SYSTEM OF BLW INVENTORY MANAGEMENT")
        self.root.geometry('1530x890+0+0')
        self.root.resizable(0,0)
        self.otp=''
        
        # LOGO
        image2= Image.open(r'images/BLWLOGO.jpeg')
        # Resize it
        resized_image2 = image2.resize((250,110))
        self.image2= ImageTk.PhotoImage(resized_image2)
        self.lbl_image2 = Label(self.root, image=self.image2,bd=0)
        self.lbl_image2.place(x=0, y=0)
        
        # LOGO
        image3= Image.open(r'images/Back.jpg')
        # Resize it
        resized_image3= image3.resize((1400, 130))
        self.image3= ImageTk.PhotoImage(resized_image3)
        self.lbl_image3 = Label(self.root, image=self.image3,bd=0)
        self.lbl_image3.place(x=240, y=0)
        
        # IMAGE2
        image1 = Image.open(r'images/LoginTrain.jpg')
        # Resize it
        resized_image1 = image1.resize((1600, 1000))
        self.image1 = ImageTk.PhotoImage(resized_image1)
        self.lbl_image1 = Label(self.root, image=self.image1,bd=0)
        self.lbl_image1.place(x=0, y=110)

        # MAIN BLINKING LABEL
        self.label = Label(self.root, text="WELCOME TO BLW INVENTORY SYSTEM", font=("Arial", 32), fg="red", bg="white")
        self.label.place(x=450, y=29)
        
        #LOGIN FRAME
        self.employee_id=StringVar()
        self.password=StringVar()
        login_frame=Frame(self.root,bd=3,bg="#EBE6E6")
        login_frame.place(x=570,y=270,width=350,height=500)
        
        title=Label(login_frame,text="Login to your Account",font=("Arial", 24), fg="#1A5CD7")
        title.place(x=0,y=30,relwidth=1)
       
        #USERNAME
        lbl_user=Label(login_frame,text="Employee ID ",font=("Arial", 24), fg="#848B06",bd=1)
        lbl_user.place(x=10,y=100)
        lbl_username=Entry(login_frame,font=("Arial", 24), fg="#000104",bg="#B8C5DA",textvariable=self.employee_id)
        lbl_username.place(x=0,y=150)
        
        #Password
        lbl_pass=Label(login_frame,text="Password",font=("Arial", 24), fg="#848B06",bd=1)
        lbl_pass.place(x=10,y=210)
        lbl_password=Entry(login_frame,font=("Arial", 24), fg="#000104",bg="#B8C5DA",show='*', textvariable=self.password)
        lbl_password.place(x=0,y=260)
        
        #BUTTON
        btn_login=Button(login_frame,text="LOGIN",font=("Arial", 20), fg="#F7F6FF",bg="#1B0596",bd=0,cursor="hand2",command=self.login)
        btn_login.place(x=120,y=320)
        
        hr=Label(login_frame,bg="#A491A6")
        hr.place(x=30,y=400,width=280,height=2)

        #Forget Password
        btn_login1=Button(login_frame,command=self.forget_window,text="Forget the password ?",font=("Times new Roman", 13), fg="#130113",bg="#ADA7C7",bd=0,cursor="hand2")
        btn_login1.place(x=90,y=420)
        
        
        # Blink parameters
        # self.send_email('26csramli@rkgit.edu.in')
        self.fade_step = 0
        self.fade_direction = 1
        self.update_blink()

    def update_blink(self):
        # Fade between black and red
        intensity = int(255 * self.fade_step / 100)
        color = f"#{intensity:02x}0000"

        self.label.config(fg=color)
        self.fade_step += self.fade_direction * 5
        if self.fade_step >= 100:
            self.fade_step = 100
            self.fade_direction = -1
        elif self.fade_step <= 0:
            self.fade_step = 0
            self.fade_direction = 1

        self.root.after(50, self.update_blink)
        
    

    def login(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.employee_id.get()=="" or self.password.get()=="":
                messagebox.showerror('Error','All fields are required',parent=self.root) 
            else:
                cur.execute("select utype   from employee where eid=? AND pass=?",(self.employee_id.get(),self.password.get()))
                user=cur.fetchone()
                if user == None:
                    messagebox.showerror('Error',"Invalid Username or Password",parent=self.root)
                else:
                    if user[0] == "Admin":
                        self.root.destroy()
                        os.system("python dashboard.py")
                    else:
                        self.root.destroy()
                        os.system("python billing.py")
        except Exception as ex:
            messagebox.showerror("error",f"error due to :{str(ex)}",parent=self.root)

    def forget_window(self):
        if self.employee_id.get() == "":
             messagebox.showerror('Error','All fields are required',parent=self.root) 

            
    def forget_window(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.employee_id.get()=="":
                messagebox.showerror('Error','Employee Id must be required',parent=self.root) 
            else:
                cur.execute("select email from employee where eid=?",(self.employee_id.get()))
                email=cur.fetchone()
                if email == None:
                    messagebox.showerror('Error',"Invalid Employee Id , try Again",parent=self.root)
                else:
                    self.var_otp=StringVar()
                    self.var_new_pass=StringVar()
                    self.var_conf_pass=StringVar()
                    # call send_email_function()
                    chk=self.send_email(email[0])
                    if chk =='f':
                        messagebox.showerror("Error","Connection error ,try again",parent=self.root)
                    else:
                        
                        self.forget_win=Toplevel(self.root)
                        self.forget_win.title("RESET PASSWORD")
                        self.forget_win.geometry("400x350+500+100")
                        self.forget_win.focus_force()
        
                        
                        title = Label(self.forget_win, text='Reset Password', font=("Times new roman", 15, 'bold'), fg="#130113", bg="#ADA7C7").pack(side=TOP,fill=X)
                        
                        lbl_reset=Label(self.forget_win, text='Enter the OTP sent on Registered Email', font=("Times new roman", 15)).place(x=20,y=40)
                        
                        txt_reset=Entry(self.forget_win,textvariable=self.var_otp,font=("Times new roman",15),bg='lightyellow').place(x=20,y=80,width=250,height=30)
                        
                        self.btn_reset=Button(self.forget_win,text="SUBMIT",command=self.validate_otp,font=("Times new roman",15),bg='lightblue')
                        self.btn_reset.place(x=280,y=80,width=80,height=30)
                        
                        lbl_new_pass=Label(self.forget_win, text='New Password', font=("Times new roman", 15)).place(x=20,y=120)
                        
                        txt_new_pass=Entry(self.forget_win,textvariable=self.var_new_pass,font=("Times new roman",15),bg='lightyellow').place(x=20,y=160,width=250,height=30)
                        
                        lbl_c_pass=Label(self.forget_win, text='Confirm Password', font=("Times new roman", 15)).place(x=20,y=200)
                        
                        txt_c_pass=Entry(self.forget_win,textvariable=self.var_conf_pass,font=("Times new roman",15),bg='lightyellow').place(x=20,y=250,width=255,height=30)
                        
                        self.btn_update=Button(self.forget_win,text="UPDATE",command=self.update_password,state=DISABLED,font=("Times new roman",15),bg='lightblue')
                        self.btn_update.place(x=150,y=300,width=100,height=30)      
        except Exception as ex:
            messagebox.showerror("error",f"error due to :{str(ex)}",parent=self.root)
            
    def update_password(self):
        if self.var_new_pass.get()=="" or self.var_conf_pass.get()=="":
            messagebox.showerror("error","Password is required",parent=self.forget_win)
        elif self.var_new_pass.get()!=self.var_conf_pass.get():
            messagebox.showerror("Error","New Password & Confirm password should be same",parent=self.forget_win)
        else:
            con=sqlite3.connect(database=r'ims.db')
            cur=con.cursor()
            try:
                cur.execute("Update employee SET pass=? where eid=?",(self.var_new_pass.get(),self.employee_id.get()))
                con.commit()
                messagebox.showinfo("Success","Password updated sucessfully",parent=self.root)
                self.forget_win.destroy()
            except Exception as ex:
                messagebox.showerror("error",f"error due to :{str(ex)}",parent=self.root)
   
    def validate_otp(self):
        if self.var_otp.get() == "":
            messagebox.showerror("Error", "Please enter the OTP", parent=self.forget_win)
            return
        try:
            if int(self.otp) == int(self.var_otp.get()):
                self.btn_update.config(state=NORMAL)
                self.btn_reset.config(state=DISABLED)
            else:
                messagebox.showerror("Error", "Invalid OTP, Try Again", parent=self.forget_win)
        except ValueError:
            messagebox.showerror("Error", "OTP must be a number", parent=self.forget_win)




    def send_email(self, to_):
        try:
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            email_ = email_pass.email_
            pass_ = email_pass.pass_
            s.login(email_, pass_)
            self.otp = int(time.strftime("%H%S%M")) + int(time.strftime("%S"))

            subj = 'BLW-Reset Password OTP'
            msg = f'Dear sir/Madam,\n\nYour Reset OTP is {str(self.otp)}.\n\nWith Regards,\nBLW Team'
            msg = "Subject:{}\n\n{}".format(subj, msg)
            s.sendmail(email_, to_, msg)
            chk = s.ehlo()
            if chk[0] == 250:
                return "s"
            else:
                return "f"
        except Exception as ex:
            print(f"Email sending failed due to: {str(ex)}")
            return "f"


root = Tk()
obj = LoginSystem(root)
root.mainloop()




