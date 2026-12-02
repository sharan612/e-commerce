from tkinter import*
import customtkinter as ctk
  
def about():
    about = Toplevel()
    about.title("About Us")
    about.state("zoomed")

    # Main Frame
    frame = ctk.CTkFrame(about, corner_radius=20, fg_color="#FFDAD3")
    frame.pack(fill="both", expand=True, padx=20, pady=20)
 
    # Heading
    heading = ctk.CTkLabel(frame, text="About Us", font=("Arial", 30, "bold"), text_color="#000000")
    heading.pack(pady=20)

    # Content Text
    content_text = (
        "Welcome to our E-Commerce Application!\n\n"
        "This project is developed as part of a minor project to understand how online\n"
        "shopping platforms work. The application provides essential features such as\n"
        "user signup, login, product viewing, and cart management.\n\n"
        "Our goal is to create a simple, secure, and user-friendly shopping interface\n"
        "while implementing real-world concepts like GUI development, database\n"
        "management, and authentication.\n\n"
        "Thank you for exploring project!"
    )

    content = ctk.CTkLabel(frame, text=content_text, font=("Arial", 18), justify="center", wraplength=650,
     text_color="#000000")
    content.pack(padx=20, pady=25)

    # Close button
    close_btn = ctk.CTkButton(frame, text="Close", command=about.destroy, width=120, height=35, corner_radius=10, 
                              fg_color="#000000", bg_color="#FFDAD3", text_color="#F8DDDD", hover_color="#000000")
    close_btn.pack(pady=35)