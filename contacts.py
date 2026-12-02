from tkinter import *
import customtkinter as ctk
 
def contact():
    contact = Toplevel()
    contact.title("Contact Us")
    contact.state("zoomed")
 
    # Main Frame
    frame = ctk.CTkFrame(contact, corner_radius=20, fg_color="#FFDAD3")
    frame.pack(fill="both", expand=True, padx=20, pady=20)
 
    # Heading
    heading = ctk.CTkLabel(frame, text="Contact Us", font=("Arial", 30, "bold"), text_color="#000000")
    heading.pack(pady=20)

    # Contact Information Text
    contact_text = (
        "We would love to hear from you!\n\n"
        "Feel free to reach out to us for any questions, suggestions, or feedback.\n\n"

        "📧 Email: fashionistas@gmail.com\n"
        "📞 Phone: +91 8*********\n"
        "\t+91 98********\n\n"

        "You can also connect with us on social media:\n"
        "• Instagram: @hellofashionistas\n"
        "• Facebook: realfashionlook\n"
        "• Twitter: @hellofashionistas\n\n"

        "Our team will respond within 24–48 hours. Thank you!"
    )

    content = ctk.CTkLabel(frame, text=contact_text, font=("Arial", 18), justify="left", wraplength=650,
                            text_color="#000000")
    content.pack(padx=20, pady=25)

    # Close button
    close_btn = ctk.CTkButton(frame, text="Close", command=contact.destroy, width=120, height=35, corner_radius=10,
                              fg_color="#000000", bg_color="#FFDAD3", text_color="#F8DDDD", hover_color="#000000")
    close_btn.pack(pady=35)