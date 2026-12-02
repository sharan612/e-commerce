from tkinter import *
from PIL import Image
import customtkinter as ctk
from signup import signfn
from login import logfn 
from products import products_page
from about import about
from contacts import contact
  
# Main Window
home = Tk()
home.state("zoomed")
home.title("Homepage")

#  BG Image
img = ctk.CTkImage(Image.open("photos/home2.jpg"), size=(1380, 660))
ryt_img_label = ctk.CTkLabel(home, image=img, text="")
ryt_img_label.place(x=0, y=55)

# Topbar
topbar = ctk.CTkFrame(home, height=60, fg_color="#FFE3DB", corner_radius=0)
topbar.pack(fill="x")
topbar.pack_propagate(0)

name=ctk.CTkLabel(topbar, text="The Fashion Lookbook", font=("Century Gothic", 24, "bold"), text_color="#5C1313")
name.pack(padx=25, pady=10, side="left")

# Buttons
actions={
    "Contacts":contact,
    "About Us":about,
    "Products":products_page,
    "Login":logfn,
    "Signup":signfn
}  
btns = ["Contacts", "About Us", "Products", "Login","Signup"]
for name in btns:
    btn = ctk.CTkButton(topbar, text=name, width=80, font=("Arial",15), fg_color="transparent",text_color="black",
                         hover_color="#F0CEC5", command=actions[name])
    btn.pack(side="right", padx=15, pady=10)

# Text frame
txt_frame=ctk.CTkFrame(home, width=300, height=150, fg_color="#E9D6CF", corner_radius=0, border_width=0)
txt_frame.place(x=80, y=480)
txt_frame.pack_propagate(False)

txt=ctk.CTkLabel(txt_frame, text="Style that Speaks", font=("Century Gothic", 28, "bold"), text_color="#2e2e2e")
txt.pack(pady=15)

shop_btn=ctk.CTkButton(txt_frame, text="Shop Now", fg_color="#800000", hover_color="#5b0000", width=130, height=40,
                        corner_radius=20, command=logfn)
shop_btn.pack(pady=20)

home.mainloop() 