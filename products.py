from tkinter import *
import customtkinter as ctk
import sqlite3
from PIL import Image
from cart import open_cart_window
 
def products_page(username):
    # Fetch products from database
    conn = sqlite3.connect("Ecomm.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name, price, image_path, category, description FROM products")
    db_products = cursor.fetchall()
    conn.close() 
 
    # Convert to dictionary format
    products = []
    for p in db_products:
        title, price, image_path, category, description = p
        products.append({"title": title,
                        "price": f"₹{price}",
                        "image_path": image_path,
                        "category": category,
                        "description":description})

    # Initialize main window 
    product = Toplevel()
    product.title("Products")
    product.state("zoomed")
    product.configure(bg="#FCCFCF")

    # ---------------------- LEFT FRAME ----------------------
    
    left_frame = ctk.CTkFrame(product, fg_color="#ffe6e6", corner_radius=0 )
    left_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    
    topbar = ctk.CTkFrame(left_frame, fg_color="#ffd6d6", corner_radius=10)
    topbar.pack(fill="x", pady=(0, 10))

    home_btn = ctk.CTkButton(topbar, text="Home",
    fg_color="#ffb3c6", hover_color="#ff99b4", text_color="black",
    width=80, command=lambda: product.destroy())
    home_btn.grid(row=0, column=0, padx=(10,5), pady=10)
    
    welcome_label = ctk.CTkLabel(topbar, text=f"Welcome, {username}",
    text_color="black", font=ctk.CTkFont(size=16, weight="bold"))
    welcome_label.grid(row=0, column=1, padx=10, pady=10)
    
    bottom_bar = ctk.CTkFrame(left_frame, fg_color="#ffd6d6", corner_radius=10)
    bottom_bar.pack(side="bottom", fill="x", padx=10, pady=(0, 10))

    # Search Entry
    search_var = ctk.StringVar()
    search_entry = ctk.CTkEntry(bottom_bar, width=250, placeholder_text="Search products...", fg_color="#ffffff",
    border_color="#ff99b4", border_width=2, text_color="black", textvariable=search_var)
    search_entry.grid(row=0, column=3, padx=5, pady=10)

    search_btn = ctk.CTkButton(bottom_bar, text="Search", fg_color="#ffb3c6", hover_color="#ff99b4", text_color="black", width=110)
    search_btn.grid(row=0, column=4, padx=5, pady=10)

    sort_label = ctk.CTkLabel(bottom_bar, text="Sort by:", fg_color="#ffd6d6", text_color="black", 
                              font=ctk.CTkFont(size=14, weight="bold"))
    sort_label.grid(row=0, column=0, padx=10, pady=10)

    # Sort OptionMenu
    sort_options = ["Default", "Price: Low→High", "Price: High→Low", "Title A→Z"]
    sort_var = ctk.StringVar(value=sort_options[0])

    sort_menu = ctk.CTkOptionMenu(master=bottom_bar, values=sort_options, variable=sort_var, fg_color="#ffb3c6", button_color="#ffb3c6",
        button_hover_color="#ff99b4", dropdown_fg_color="#ffe6e6", dropdown_hover_color="#ffb3c6", dropdown_text_color="black",
        text_color="black", width=150)
    sort_menu.grid(row=0, column=1, padx=5, pady=10)

    #  SCROLLABLE PRODUCT AREA 
    product_area = ctk.CTkScrollableFrame(left_frame, fg_color="#ffe6e6", scrollbar_button_color="#F8B2B2",
        scrollbar_button_hover_color="#FCC4C4")
    product_area.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    #  Display function 
    def display_products(prod_list):
        # Clear previous products
        for widget in product_area.winfo_children():
            widget.destroy()

        columns = 6
        for col in range(columns):
            product_area.grid_columnconfigure(col, weight=1, uniform="product_columns")
            
        for index, prod in enumerate(prod_list):
            row = index // columns
            col = index % columns

            card = ctk.CTkFrame(product_area, fg_color="#ffd6d6", corner_radius=10, width=170, height=250)
            card.grid_propagate(False)
            card.grid(row=row, column=col, padx=5, pady=5, sticky = "n")

            # Image
            if prod["image_path"]:
                try:
                    pil_image = Image.open(prod["image_path"])
                    pil_image = pil_image.resize((110, 110), Image.LANCZOS)
                    tk_image = ctk.CTkImage(light_image=pil_image, dark_image=pil_image, size=(110, 110))
                    img = ctk.CTkLabel(card, image=tk_image, text="")
                    img.image = tk_image  # keep reference
                    img.pack(pady=(10, 5))
                except:
                    img = ctk.CTkLabel(card, text="Image error", fg_color="#ffffff", width=110, height=110)
                    img.pack(pady=(10,5))
            else:
                img = ctk.CTkLabel(card, text="No Image", fg_color="#ffffff", width=110, height=110)
                img.pack(pady=(10,5))

            # Title
            ctk.CTkLabel(card, text=prod["title"], text_color="black", wraplength=150, height=36, 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=2)

            # Price
            ctk.CTkLabel(card, text=f"{prod['price']}", text_color="black",
                        font=ctk.CTkFont(size=13)).pack(pady=2)
            
            # CATEGORY 
            category = prod.get("category") or "Uncategorized"
            ctk.CTkLabel(card, text=f"Category: {category}", text_color="black", font=ctk.CTkFont(size=14)).pack(pady=2)

            # DESCRIPTION 
            description = prod.get("description") or "No description"
            short_desc = description[:45] + "..." if len(description) > 45 else description

            ctk.CTkLabel(card, text=short_desc, text_color="black", font=ctk.CTkFont(size=12), justify="left", wraplength=220).pack(pady=(2,10))
            
            def add_to_cart(prod):
                cart_items.append(prod)
                refresh_cart()

                conn = sqlite3.connect("Ecomm.db")
                conn.execute("""
                    INSERT INTO cart_items
                        (username, title, price, image_path, category, description)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    username,
                    prod["title"],
                    prod["price"],
                    prod["image_path"],
                    prod["category"],
                    prod["description"]
                ))
                conn.commit()
                conn.close()

        # Add to Cart Button
            ctk.CTkButton(card, text="Add to Cart", fg_color="#ffb3c6", hover_color="#ff99b4",
                        text_color="black", width=80, command=lambda p=prod: add_to_cart(p)).pack(pady=5)

    # Search function 
    def search_products():
        query = search_var.get().lower()
        filtered = [p for p in products if query in p["title"].lower()]
        display_products(filtered)

    search_btn.configure(command=search_products)

    #  CATEGORY FILTER 
    category_options = ["All", "Men", "Women", "Kids"]
    category_var = ctk.StringVar(value=category_options[0])

    category_menu = ctk.CTkOptionMenu(master=bottom_bar, values=category_options, variable=category_var,
        fg_color="#ffb3c6", button_color="#ffb3c6", button_hover_color="#ff99b4", dropdown_fg_color="#ffe6e6",
        dropdown_hover_color="#ffb3c6", dropdown_text_color="black", text_color="black", width=120)
    category_menu.grid(row=0, column=2, padx=5, pady=10)

    #  Apply Filters 
    def apply_filters(_=None):
        # Start with all products
        filtered = products.copy()

        # Apply category filter first
        cat_choice = category_var.get()
        if cat_choice != "All":
            filtered = [p for p in filtered if p.get("category","").lower() == cat_choice.lower()]

        # Apply sort filter
        sort_choice = sort_var.get()
        if sort_choice == "Price: Low→High":
            filtered = sorted(filtered, key=lambda x: float(x["price"].replace("₹","")))
        elif sort_choice == "Price: High→Low":
            filtered = sorted(filtered, key=lambda x: float(x["price"].replace("₹","")), reverse=True)
        elif sort_choice == "Title A→Z":
            filtered = sorted(filtered, key=lambda x: x["title"])

        display_products(filtered)

    # Connect both option menus to the same apply_filters function
    sort_menu.configure(command=apply_filters)
    category_menu.configure(command=apply_filters)

    # Initial display
    display_products(products)

    # ------------ RIGHT FRAME ---------------
    
    right_frame = ctk.CTkFrame(product, fg_color="#ffd6d6", width=280, corner_radius=10)
    right_frame.pack(side="right", fill="y", padx=10, pady=10)

    cart_title = ctk.CTkLabel(right_frame, text="Your Cart", text_color="black", fg_color="transparent",
        font=ctk.CTkFont(size=20, weight="bold"))
    cart_title.pack(pady=(10,5))

    # Scrollable cart display area
    cart_display = ctk.CTkScrollableFrame(right_frame, fg_color="#ffe6e6", corner_radius=10, width=250,
        height=400, scrollbar_button_color="#F8B2B2", scrollbar_button_hover_color="#FC9F9F")
    cart_display.pack(fill="both", expand=True, padx=10, pady=10)

    # This list will store added items
    cart_items = []

    conn = sqlite3.connect("Ecomm.db")
    cursor = conn.cursor()
    cursor.execute("""
        SELECT title, price, image_path, category, description
        FROM cart_items
        WHERE username = ?
    """, (username,))
    for row in cursor.fetchall():
        title, price, image_path, category, description = row
        cart_items.append({
            "title": title,
            "price": price,
            "image_path": image_path,
            "category": category,
            "description": description
        })
    conn.close()

    # Function to refresh cart UI
    def refresh_cart():
        for widget in cart_display.winfo_children():
            widget.destroy()

        if not cart_items:
            ctk.CTkLabel(cart_display, text="Your cart is empty", text_color="black").pack(pady=10)
            return

        for item in cart_items:
            ctk.CTkLabel( cart_display, text=f"{item['title']} - {item['price']}",
                text_color="black", anchor="w").pack(fill="x", padx=10, pady=5)

    refresh_cart()

    def clear_cart(username, cart_items, refresh_cart):
        conn = sqlite3.connect("Ecomm.db")
        conn.execute(
            "DELETE FROM cart_items WHERE username = ?",
            (username,)
        )
        conn.commit()
        conn.close()

        cart_items.clear()
        refresh_cart()

    # Clear Cart Button
    clear_btn = ctk.CTkButton(right_frame, text="Clear Cart", fg_color="#ff99b4", hover_color="#ff7fa0",
        text_color="black", width=220, command=lambda: clear_cart(username, cart_items, refresh_cart))
    clear_btn.pack(pady=(10,4))

    # Buy Now Button
    buy_btn = ctk.CTkButton(right_frame, text="Buy Now", fg_color="#ffb3c6", hover_color="#ff99b4",
        text_color="black", width=220, command=lambda: open_cart_window(cart_items))
    buy_btn.pack(pady=(4,20))
    
# if __name__ == "__main__":
#     product = ctk.CTk()
#     product.withdraw()  # Hide the empty root window
#     products_page("test_user")
#     product.mainloop()