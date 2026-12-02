from tkinter import *
import customtkinter as ctk
 
def open_cart_window(cart_items):
    # ------------------ CART WINDOW ------------------
    cart_win = Tk()
    cart_win.title("Your Cart")
    cart_win.geometry("400x500")  # smaller window
    cart_win.configure(bg="#FCCFCF")
 
    # Title 
    cart_title = ctk.CTkLabel(cart_win, text="Your Cart", text_color="black", font=ctk.CTkFont(size=20, weight="bold"))
    cart_title.pack(pady=(10,5))

    # Scrollable cart area
    cart_display = ctk.CTkScrollableFrame(cart_win, fg_color="#ffe6e6", corner_radius=10, width=350, height=300,
        scrollbar_button_color="#F8B2B2", scrollbar_button_hover_color="#FC9F9F")
    cart_display.pack(fill="both", expand=True, padx=10, pady=10)

    # Display cart items
    if not cart_items:
        empty_label = ctk.CTkLabel(cart_display, text="Your cart is empty", text_color="black")
        empty_label.pack(pady=10)
    else:
        for item in cart_items:
            ctk.CTkLabel(
                cart_display,
                text=f"{item['title']} - {item['price']}",
                text_color="black",
                anchor="w"
            ).pack(fill="x", padx=10, pady=5)

    # Payment options
    payment_var = ctk.StringVar(value="UPI")

    payment_label = ctk.CTkLabel(cart_win, text="Choose Payment Method:", text_color="black",
                                 font=ctk.CTkFont(size=14, weight="bold"))
    payment_label.pack(pady=(10,2))

    ctk.CTkRadioButton(cart_win, text="UPI", variable=payment_var, value="UPI", text_color="black", hover_color="#ff99b4",
                       fg_color="#ffb3c6").pack(pady=2)
    ctk.CTkRadioButton(cart_win, text="Cash on Delivery (COD)", variable=payment_var, value="COD", fg_color="#ffb3c6",hover_color="#ff99b4",
                       text_color="black").pack(pady=2)

    # Confirm payment button
    def confirm_payment():
        method = payment_var.get()
        print(f"Payment Method Selected: {method}")
        print("Order Confirmed ✅")
        confirmation_label = ctk.CTkLabel(cart_win, text="Order Confirmed ✅", text_color="green",
                                          font=ctk.CTkFont(size=16, weight="bold"))
        confirmation_label.pack(pady=10)
        # Optionally clear cart here if needed
        cart_items.clear()
        for widget in cart_display.winfo_children():
            widget.destroy()
        ctk.CTkLabel(cart_display, text="Your cart is empty", text_color="black").pack(pady=10)

    confirm_btn = ctk.CTkButton(cart_win, text="Confirm Payment", fg_color="#fda1b8", hover_color="#ff99b4",
                                text_color="black", width=200, command=confirm_payment)
    confirm_btn.pack(pady=10)

    cart_win.mainloop()