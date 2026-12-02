from tkinter import * 
from PIL import Image
from connection import get_connection
from tkinter import messagebox
import customtkinter as ctk
from products import products_page
  
def logfn():
    logwin = Toplevel()
    logwin.title("login")
    logwin.state("zoomed")
  
    bg_image = ctk.CTkImage(light_image=Image.open("photos/homebg.jpg"), size=(1380, 710))
    bg_label = ctk.CTkLabel(logwin, text="", image=bg_image)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    def open_signup():
        logwin.destroy()
        from signup import signfn
        signfn()

    def userlogin():
        username = uentry.get()
        password = pentry.get()
        userdata = (username, password)

        if not username or not password:
            messagebox.showwarning("Input Error", "All fields are required!", parent=logwin)
            return

        try:
            con = get_connection()
            cur = con.cursor()
            query = "select * from users where uname=? and pass=?"
            cur.execute(query, userdata)
            res = cur.fetchone()
            if res:
                messagebox.showinfo("Success", "Login Done", parent=logwin)
                products_page(username)
                logwin.destroy()
            else:
                messagebox.showwarning("Error", "Invalid username or password", parent=logwin)
            con.close()

        except Exception as ex:
            print("Login Error:", ex)
            messagebox.showerror("Error", "Error", parent=logwin)

    # Frame (Peach)
    f2 = ctk.CTkFrame(logwin, height=470, width=380, corner_radius=0, fg_color="#FFE5D9")
    f2.place(relx=0.5, rely=0.5, anchor="center")

    signin = ctk.CTkLabel(f2, text="Sign In", font=("Verdana", 20, "bold"), text_color="#5A3E36")
    signin.place(relx=0.5, y=35, anchor="center")

    uentry = ctk.CTkEntry(f2, placeholder_text="Username", font=("Verdana", 13),
                          height=40, width=320, fg_color="#FFF7F3",
                          text_color="#5A3E36", corner_radius=20)
    uentry.place(relx=0.5, y=140, anchor=CENTER)

    pentry = ctk.CTkEntry(f2, placeholder_text="Password", font=("Verdana", 13),
                          height=40, width=320, fg_color="#FFF7F3",
                          text_color="#5A3E36", show="*", corner_radius=20)
    pentry.place(relx=0.5, y=190, anchor=CENTER)

    def toggle_password():
        if pentry.cget("show") == "*":
            pentry.configure(show="")
            toggle_btn.configure(text="👁")
        else:
            pentry.configure(show="*")
            toggle_btn.configure(text="👁️")

    toggle_btn = Button(f2, text="👁️", font=(14), fg="#5A3E36", bg="#FFF7F3",
                        command=toggle_password, bd=0)
    toggle_btn.place(x=302, y=175, width=40, height=30)

    lgbtn = ctk.CTkButton(f2, text="LOG IN", font=("Verdana", 14, "bold"),
                          fg_color="#5A3E36", text_color="#FFFFFF",
                          hover_color="#3F2A24", corner_radius=20,
                          width=250, height=40, command=userlogin)
    lgbtn.place(relx=0.5, y=380, anchor=CENTER)

    close_btn = Button(f2, text="✕", command=logwin.destroy, fg="#5A3E36",
                       bg="#FFE5D9", bd=0, activebackground="#F5CBBF")
    close_btn.place(x=350, y=10)

    Button(f2, text="Don't have an account? SIGN UP", fg="#5A3E36",
           bg="#FFE5D9", bd=0, command=open_signup,
           activebackground="#F5CBBF").place(relx=0.5, y=430, anchor=CENTER)
