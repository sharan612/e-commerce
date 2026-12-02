from tkinter import *
from PIL import Image
import customtkinter as ctk
from connection import get_connection
from tkinter import messagebox
from login import logfn
  
def signfn(): 
    swin = Toplevel()
    swin.title("signup")
    swin.state("zoomed")

    # Background
    bg_image = ctk.CTkImage(light_image=Image.open("photos/homebg.jpg"), size=(1380, 710))
    bg_label = ctk.CTkLabel(swin, text="", image=bg_image)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    def open_login():
        swin.destroy()
        from login import logfn
        logfn()

    def add_to_db():
        fullname = fentry.get()
        username = uentry.get()
        email = eentry.get()
        password = pentry.get()
        data = (fullname, username, email, password)

        if not fullname or not username or not email or not password:
            messagebox.showwarning("Input Error", "All fields are required!", parent=swin)
            return

        try:
            con = get_connection()
            cur = con.cursor()
            q = "insert into users(fname, uname, email, pass) values (?,?,?,?)"
            cur.execute(q, data)
            con.commit()
            messagebox.showinfo("Success", "Signup successful", parent=swin)
            logfn()
            swin.destroy()

            fentry.delete(0, 'end')
            uentry.delete(0, 'end')
            eentry.delete(0, 'end')
            pentry.delete(0, 'end')
            con.close()

        except Exception as e:
            print(e)
            messagebox.showerror("Error", "Error in signup", parent=swin)

        finally:
            if con is not None:
                con.close()

    # Frame (Peach theme)
    f1 = ctk.CTkFrame(swin, height=500, width=380, corner_radius=0, fg_color="#FFE5D9")
    f1.place(relx=0.5, rely=0.5, anchor="center")

    acc = ctk.CTkLabel(f1, text="Create an account", font=("Verdana", 20, "bold"), text_color="#5A3E36")
    acc.place(relx=0.5, y=35, anchor="center")

    # Inputs (soft off-white)
    fentry = ctk.CTkEntry(f1, placeholder_text="Fullname", font=("Verdana", 13), height=40, width=320,
                          corner_radius=20, fg_color="#FFF7F3", text_color="#5A3E36")
    fentry.place(relx=0.5, y=120, anchor=CENTER)

    uentry = ctk.CTkEntry(f1, placeholder_text="Username", font=("Verdana", 13), height=40, width=320,
                          corner_radius=20, fg_color="#FFF7F3", text_color="#5A3E36")
    uentry.place(relx=0.5, y=175, anchor=CENTER)

    eentry = ctk.CTkEntry(f1, placeholder_text="Email", font=("Verdana", 13), height=40, width=320,
                          corner_radius=20, fg_color="#FFF7F3", text_color="#5A3E36")
    eentry.place(relx=0.5, y=230, anchor=CENTER)

    pentry = ctk.CTkEntry(f1, placeholder_text="Password", font=("Verdana", 13), height=40, width=320, show="*",
                          corner_radius=20, fg_color="#FFF7F3", text_color="#5A3E36")
    pentry.place(relx=0.5, y=285, anchor=CENTER)

    # Show/Hide password
    def toggle_password():
        if pentry.cget("show") == "*":
            pentry.configure(show="")
            toggle_btn.configure(text="👁")
        else:
            pentry.configure(show="*")
            toggle_btn.configure(text="👁️")

    toggle_btn = Button(f1, text="👁️", font=(14), fg="#5A3E36", bg="#FFF7F3", command=toggle_password, bd=0)
    toggle_btn.place(x=302, y=270, width=40, height=30)

    # Signup Button
    snbtn = ctk.CTkButton(f1, text="SIGNUP", font=("Verdana", 14, "bold"), fg_color="#5A3E36",
                          text_color="#ffffff", hover_color="#3F2A24", height=40, width=250,
                          corner_radius=20, command=add_to_db)
    snbtn.place(relx=0.5, y=420, anchor=CENTER)

    # Close button
    close_btn = Button(f1, text="✕", command=swin.destroy, fg="#5A3E36", bg="#FFE5D9",
                       bd=0, activebackground="#F5CBBF")
    close_btn.place(x=350, y=10)

    # Go to Login
    Button(f1, text="Already have an account? LOG IN", bg="#FFE5D9", fg="#5A3E36", bd=0,
           command=open_login, activebackground="#F5CBBF").place(relx=0.5, y=470, anchor=CENTER)
