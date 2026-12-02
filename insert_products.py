import sqlite3

# Connect to database
conn = sqlite3.connect("Ecomm.db")
cursor = conn.cursor()

# Clear table so it doesn't duplicate each run
cursor.execute("DELETE FROM products")
  
# Products to insert
products_to_add = [
    ("Red Dress", 1199, "photos/red_dress.jpg", "Women", "Short Red Dress, Party Wear"),
    ("Green Top", 499, "photos/green_top.jpg", "Women", "Trendy Stylish Top"),
    ("Black Jacket", 1499, "photos/black_jacket.jpg", "Men", "Warm Leather Jacket"),
    ("White Shirt", 349, "photos/white_shirt.jpg", "Women", "Plain White Shirt"),
    ("Red Kurti", 249, "photos/red_kurti.jpg", "Women", "Floral Short Kurti"),
    ("Pink Suit", 1349, "photos/pink_suit.jpg", "Women", "Ethnic Suit"),
    ("Black Top", 299, "photos/black_top.jpg", "Women", "Full Sleeves Top"),
    ("White Shirt", 999, "photos/whiteblue_shirt.jpg", "Men", "Drop Shoulder Shirt"),
    ("Winter Top", 1349, "photos/whitelined_top.jpg", "Women", "White Winter Top"),
    ("Overcoat", 1349, "photos/printed_overcoat.jpg", "Men", "Shirt Drop Shoulder Overcoat"),
    ("Zipper Sweatshirt", 1349, "photos/zipper_sweat.jpg", "Men", "Green Zipper Sweat"),
    ("Boy's Shirt", 1349, "photos/Whiteblue_shirt.jpg", "Men", "White Blue Shirt"),
    ("Black Jeans", 1349, "photos/black_jeans.jpg", "Women", "SHIEN pants"),
    ("Cropped Jacket", 1349, "photos/cropped.jpg", "Women", "abardina jacket"),
    ("Blue Pants", 1349, "photos/1.jpg", "Men", "Everyday Pants"),
    ("Girls Frock", 1349, "photos/2.jpg", "Kids", "Girls Frock")

]

# Insert
cursor.executemany(
    "INSERT INTO products (name, price, image_path, category, description) VALUES (?, ?, ?, ?, ?)",
    products_to_add
)

conn.commit()
conn.close()

print("Products inserted successfully!")