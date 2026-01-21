import tkinter as tk
from tkinter import ttk, messagebox
from pymongo import MongoClient
from datetime import datetime
import os

# ================= DATABASE =================
client = MongoClient("mongodb://localhost:27017/")
db = client["jothi_hollow_blocks"]
stock = db["stock"]
supplier = db["supplier"]
purchase = db["purchase"]

# Create indexes for unique fields
supplier.create_index("supplier_name", unique=True)

# --------- Sample Supplier Data (one time) ----------
suppliers_data = [
    {"supplier_name": "Ramco_Cement", "material": "Cement"},
    {"supplier_name": "UltraTech", "material": "Cement"},
    {"supplier_name": "River_Sand_Traders", "material": "Sand"},
    {"supplier_name": "Blue_Metal_Supply", "material": "Blue Metal"}
]

for supp in suppliers_data:
    if supplier.find_one({"supplier_name": supp["supplier_name"]}) is None:
        supplier.insert_one(supp)

# ================= LOGIN =================
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "123"

# ================= COLORS =================

DARK = "#2c3e50"
LIGHT = "#ecf0f1"
BTN = "#3498db"
GREEN = "#27ae60"
RED = "#e74c3c"
ACCENT = "#16a085"
BG_PANEL = "#ffffff"
TEXT_DARK = "#2c3e50"
HOVER_BTN = "#2980b9"

BLOCK_VARIETIES = [
    "4 Inch Hollow Block",
    "6 Inch Hollow Block",
    "8 Inch Hollow Block",
    "Solid Block",
    "Paver Block"
]

# ================= LOGIN =================
def login():
    if user_entry.get() == ADMIN_USERNAME and pass_entry.get() == ADMIN_PASSWORD:
        login_win.destroy()
        dashboard()
    else:
        messagebox.showerror("Error", "Invalid Username or Password")

# ================= DASHBOARD =================
def dashboard():
    root = tk.Tk()
    root.title("Jothi Hollow Blocks - Management System")
    root.geometry("1280x700")
    root.configure(bg=LIGHT)
    root.resizable(True, True)

    # Sidebar
    side = tk.Frame(root, bg=DARK, width=200)
    side.pack(side="left", fill="y")
    side.pack_propagate(False)

    # Sidebar Header
    header_frame = tk.Frame(side, bg=ACCENT, height=80)
    header_frame.pack(fill="x")
    header_frame.pack_propagate(False)
    
    tk.Label(
        header_frame, text="JOTHI\nHOLLOW\nBLOCKS",
        fg="white", bg=ACCENT,
        font=("Segoe UI", 13, "bold"),
        justify="center"
    ).pack(expand=True)

    # Divider
    tk.Frame(side, bg=ACCENT, height=2).pack(fill="x", pady=10)

    # Main Content Area
    content = tk.Frame(root, bg=LIGHT)
    content.pack(side="right", expand=True, fill="both")

    main = tk.Frame(content, bg=LIGHT)
    main.pack(side="left", expand=True, fill="both", padx=0, pady=0)

    def clear():
        for w in main.winfo_children():
            w.destroy()

    # ================= ABOUT =================
    def about():
        clear()
        
        # Title
        title_frame = tk.Frame(main, bg=ACCENT, height=70)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📊 Dashboard",
                 font=("Segoe UI", 24, "bold"),
                 bg=ACCENT, fg="white").pack(padx=20, pady=15, anchor="w")
        
        # Content
        content_frame = tk.Frame(main, bg=BG_PANEL)
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        tk.Label(content_frame, 
                 text="Jothi Hollow Blocks",
                 font=("Segoe UI", 20, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(pady=20)
        
        tk.Label(
            content_frame,
            text="Manufacturing & Supply Management System\n\n"
                 "✓ Manage Stock\n"
                 "✓ Purchase Orders\n"
                 "✓ Sales Invoicing\n"
                 "✓ Supplier Management",
            font=("Segoe UI", 12),
            bg=BG_PANEL, fg=TEXT_DARK,
            justify="left"
        ).pack(pady=20)

    # ================= VIEW STOCK =================
    def view_stock():
        clear()
        
        title_frame = tk.Frame(main, bg=ACCENT, height=70)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="📦 View Stock",
                 font=("Segoe UI", 24, "bold"),
                 bg=ACCENT, fg="white").pack(padx=20, pady=15, anchor="w")

        # Table container
        table_frame = tk.Frame(main, bg=BG_PANEL)
        table_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Configure style for treeview
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", 
                       font=("Segoe UI", 10),
                       rowheight=30,
                       bg=BG_PANEL,
                       foreground=TEXT_DARK)
        style.configure("Treeview.Heading",
                       font=("Segoe UI", 11, "bold"),
                       background=ACCENT,
                       foreground="white")
        style.map('Treeview', background=[('selected', ACCENT)])

        tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Qty", "Price"), show="headings", height=15)
        tree.pack(fill="both", expand=True)

        tree.column("ID", width=50)
        tree.column("Name", width=300)
        tree.column("Qty", width=100)
        tree.column("Price", width=100)

        tree.heading("ID", text="ID")
        tree.heading("Name", text="Product Name")
        tree.heading("Qty", text="Quantity")
        tree.heading("Price", text="Price (₹)")

        for doc in stock.find():
            tree.insert("", "end", values=(str(doc.get("_id"))[:8], doc.get("name"), doc.get("quantity"), f"₹{doc.get('price')}"))

    # ================= MANAGE STOCK =================
    def manage_stock():
        clear()
        
        title_frame = tk.Frame(main, bg=ACCENT, height=70)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="➕ Manage Stock",
                 font=("Segoe UI", 24, "bold"),
                 bg=ACCENT, fg="white").pack(padx=20, pady=15, anchor="w")

        form_frame = tk.Frame(main, bg=BG_PANEL)
        form_frame.pack(fill="x", padx=30, pady=30)

        # Block Name
        tk.Label(form_frame, text="Block Name", 
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        name = ttk.Combobox(form_frame, width=35, state="readonly", font=("Segoe UI", 10))
        name["values"] = BLOCK_VARIETIES
        name.pack(pady=(0, 20), ipady=5, fill="x")

        # Quantity
        tk.Label(form_frame, text="Quantity",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        qty = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        qty.pack(pady=(0, 20), ipady=8, fill="x")

        # Price
        tk.Label(form_frame, text="Price (₹)",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        price = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        price.pack(pady=(0, 25), ipady=8, fill="x")

        def add_stock():
            if not name.get() or not qty.get().isdigit() or not price.get().replace('.','',1).isdigit():
                messagebox.showerror("Error", "Please enter valid details")
                return

            stock.insert_one({
                "name": name.get(),
                "quantity": int(qty.get()),
                "price": float(price.get())
            })
            messagebox.showinfo("Success", "✓ Stock Added Successfully")
            name.set("")
            qty.delete(0, "end")
            price.delete(0, "end")

        btn_frame = tk.Frame(form_frame, bg=BG_PANEL)
        btn_frame.pack(fill="x", pady=10)
        
        add_btn = tk.Button(
            btn_frame, text="Add Stock",
            bg=GREEN, fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", bd=0, cursor="hand2",
            command=add_stock, width=20
        )
        add_btn.pack(side="left", ipady=8)
        
        def on_enter(e):
            add_btn.config(bg="#229954")
        def on_leave(e):
            add_btn.config(bg=GREEN)
        add_btn.bind("<Enter>", on_enter)
        add_btn.bind("<Leave>", on_leave)

    # ================= PURCHASE =================
    def purchase():
        clear()

        title_frame = tk.Frame(main, bg=ACCENT, height=70)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(
            title_frame, text="🛒 Raw Material Purchase",
            font=("Segoe UI", 24, "bold"),
            bg=ACCENT, fg="white"
        ).pack(padx=20, pady=15, anchor="w")

        form_frame = tk.Frame(main, bg=BG_PANEL)
        form_frame.pack(fill="x", padx=30, pady=20)

        # Supplier
        tk.Label(form_frame, text="Supplier",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        supplier_combo = ttk.Combobox(form_frame, width=35, font=("Segoe UI", 10))
        supplier_combo.pack(pady=(0, 20), ipady=5, fill="x")

        # Material
        tk.Label(form_frame, text="Raw Material",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        material = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        material.pack(pady=(0, 20), ipady=8, fill="x")

        # Quantity
        tk.Label(form_frame, text="Quantity",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        qty = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        qty.pack(pady=(0, 20), ipady=8, fill="x")

        # Price
        tk.Label(form_frame, text="Price (₹)",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        price = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        price.pack(pady=(0, 25), ipady=8, fill="x")

        supplier_combo["values"] = [supp["supplier_name"] for supp in db.supplier.find()]

        def auto_material(event):
            supp = db.supplier.find_one({"supplier_name": supplier_combo.get()})
            if supp:
                material.delete(0, "end")
                material.insert(0, supp["material"])

        supplier_combo.bind("<<ComboboxSelected>>", auto_material)

        def save_purchase():
            if not qty.get().isdigit() or not price.get().replace('.','',1).isdigit():
                messagebox.showerror("Error", "Please enter valid quantity & price")
                return

            now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            db.purchase.insert_one({
                "material": material.get(),
                "supplier": supplier_combo.get(),
                "quantity": int(qty.get()),
                "price": float(price.get()),
                "datetime": now
            })
            messagebox.showinfo("Success", "✓ Purchase Saved Successfully")
            qty.delete(0, "end")
            price.delete(0, "end")
            material.delete(0, "end")
            supplier_combo.set("")
            load_purchase()

        save_btn = tk.Button(
            form_frame, text="Save Purchase",
            bg=GREEN, fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", bd=0, cursor="hand2",
            command=save_purchase
        )
        save_btn.pack(pady=10, ipady=8, fill="x")
        
        def on_enter(e):
            save_btn.config(bg="#229954")
        def on_leave(e):
            save_btn.config(bg=GREEN)
        save_btn.bind("<Enter>", on_enter)
        save_btn.bind("<Leave>", on_leave)

        # Purchase List
        table_frame = tk.Frame(main, bg=BG_PANEL)
        table_frame.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        
        style = ttk.Style()
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=28)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"),
                       background=ACCENT, foreground="white")
        style.map('Treeview', background=[('selected', ACCENT)])

        tree = ttk.Treeview(
            table_frame,
            columns=("ID", "Material", "Supplier", "Qty", "Price", "Date"),
            show="headings", height=12
        )
        tree.pack(fill="both", expand=True)

        tree.column("ID", width=60)
        tree.column("Material", width=120)
        tree.column("Supplier", width=140)
        tree.column("Qty", width=80)
        tree.column("Price", width=100)
        tree.column("Date", width=130)

        for col in ("ID", "Material", "Supplier", "Qty", "Price", "Date"):
            tree.heading(col, text=col)

        def load_purchase():
            tree.delete(*tree.get_children())
            for doc in db.purchase.find().sort("_id", -1):
                tree.insert("", "end", values=(str(doc.get("_id"))[:8], doc.get("material"), doc.get("supplier"), doc.get("quantity"), f"₹{doc.get('price')}", doc.get("datetime")))

        load_purchase()

    # ================= SALES =================
    def sales():
        clear()
        
        title_frame = tk.Frame(main, bg=ACCENT, height=70)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        tk.Label(title_frame, text="💰 Sales Order",
                 font=("Segoe UI", 24, "bold"),
                 bg=ACCENT, fg="white").pack(padx=20, pady=15, anchor="w")

        form_frame = tk.Frame(main, bg=BG_PANEL)
        form_frame.pack(fill="x", padx=30, pady=30)

        # Customer Name
        tk.Label(form_frame, text="Customer Name",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        cust = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        cust.pack(pady=(0, 20), ipady=8, fill="x")

        # Product
        tk.Label(form_frame, text="Product",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        product = ttk.Combobox(form_frame, width=35, font=("Segoe UI", 10))
        product.pack(pady=(0, 20), ipady=5, fill="x")

        product["values"] = [s["name"] for s in db.stock.find()]

        # Quantity
        tk.Label(form_frame, text="Quantity",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_PANEL, fg=TEXT_DARK).pack(anchor="w", pady=(0, 5))
        qty = tk.Entry(form_frame, width=35, font=("Segoe UI", 10), relief="flat", bg=LIGHT)
        qty.pack(pady=(0, 25), ipady=8, fill="x")

        def invoice():
            if not cust.get() or not product.get() or not qty.get():
                messagebox.showerror("Error", "Please fill all fields")
                return
                
            stock_item = db.stock.find_one({"name": product.get()})
            if not stock_item:
                messagebox.showerror("Error", "Product not found")
                return
                
            price_val = stock_item["price"]
            q = int(qty.get())
            subtotal = q * price_val
            gst = subtotal * 0.18
            total = subtotal + gst
            now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            text = f"""
╔═══════════════════════════════════════╗
║   JOTHI HOLLOW BLOCKS - INVOICE       ║
╚═══════════════════════════════════════╝

Date: {now}
Customer: {cust.get()}

Product: {product.get()}
Quantity: {q}
Unit Price: ₹{price_val:.2f}

────────────────────────────────────────
Sub Total:     ₹{subtotal:.2f}
GST (18%):     ₹{gst:.2f}
────────────────────────────────────────
TOTAL:         ₹{total:.2f}
════════════════════════════════════════

Thank you for your business!
"""

            win = tk.Toplevel()
            win.title("Invoice - Jothi Hollow Blocks")
            win.geometry("500x600")
            win.configure(bg=BG_PANEL)

            # Header
            header = tk.Frame(win, bg=ACCENT, height=50)
            header.pack(fill="x")
            header.pack_propagate(False)
            
            tk.Label(header, text="📄 Invoice", 
                    font=("Segoe UI", 14, "bold"),
                    bg=ACCENT, fg="white").pack(pady=10)

            # Invoice text
            text_frame = tk.Frame(win, bg=BG_PANEL)
            text_frame.pack(fill="both", expand=True, padx=20, pady=20)
            
            t = tk.Text(text_frame, font=("Courier New", 9), bg=LIGHT, fg=TEXT_DARK)
            t.pack(fill="both", expand=True)
            t.insert("end", text)
            t.config(state="disabled")

            # Buttons
            btn_frame = tk.Frame(win, bg=BG_PANEL)
            btn_frame.pack(fill="x", padx=20, pady=10)

            def print_invoice():
                fname = f"invoice_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(fname, "w") as f:
                    f.write(text)
                messagebox.showinfo("Success", f"Invoice saved as {fname}")
                
            print_btn = tk.Button(btn_frame, text="Print Invoice",
                                 bg=GREEN, fg="white",
                                 font=("Segoe UI", 10, "bold"),
                                 relief="flat", bd=0, cursor="hand2",
                                 command=print_invoice)
            print_btn.pack(side="left", padx=5, ipady=8, fill="x", expand=True)
            
            close_btn = tk.Button(btn_frame, text="Close",
                                 bg=RED, fg="white",
                                 font=("Segoe UI", 10, "bold"),
                                 relief="flat", bd=0, cursor="hand2",
                                 command=win.destroy)
            close_btn.pack(side="left", padx=5, ipady=8, fill="x", expand=True)

        inv_btn = tk.Button(
            form_frame, text="Generate Invoice",
            bg=GREEN, fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat", bd=0, cursor="hand2",
            command=invoice
        )
        inv_btn.pack(ipady=8, fill="x")
        
        def on_enter(e):
            inv_btn.config(bg="#229954")
        def on_leave(e):
            inv_btn.config(bg=GREEN)
        inv_btn.bind("<Enter>", on_enter)
        inv_btn.bind("<Leave>", on_leave)

    # ================= LOGOUT =================
    def logout():
        root.destroy()
        main_login()

    def menu(text, cmd, color=BTN):
        btn = tk.Button(
            side, text=text,
            bg=color, fg="white",
            font=("Segoe UI", 10, "bold"),
            bd=0, height=2,
            relief="flat",
            cursor="hand2",
            command=cmd
        )
        
        def on_enter(e):
            if color == RED:
                btn.config(bg="#c0392b")
            else:
                btn.config(bg=HOVER_BTN)
        
        def on_leave(e):
            btn.config(bg=color)
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn

    menu("📊 Home", about).pack(fill="x", padx=10, pady=8)
    menu("📦 View Stock", view_stock).pack(fill="x", padx=10, pady=8)
    menu("➕ Manage Stock", manage_stock).pack(fill="x", padx=10, pady=8)
    menu("🛒 Purchase", purchase).pack(fill="x", padx=10, pady=8)
    menu("💰 Sales Order", sales).pack(fill="x", padx=10, pady=8)
    
    # Spacer
    tk.Frame(side, bg=DARK).pack(fill="y", expand=True)
    
    menu("🚪 Logout", logout, RED).pack(fill="x", padx=10, pady=8)

    about()
    root.mainloop()

# ================= LOGIN WINDOW =================
def main_login():
    global login_win, user_entry, pass_entry

    login_win = tk.Tk()
    login_win.title("Admin Login - Jothi Hollow Blocks")
    login_win.geometry("450x380")
    login_win.configure(bg=DARK)
    login_win.resizable(False, False)
    
    # Center the window on screen
    login_win.update_idletasks()
    width = login_win.winfo_width()
    height = login_win.winfo_height()
    x = (login_win.winfo_screenwidth() // 2) - (width // 2)
    y = (login_win.winfo_screenheight() // 2) - (height // 2)
    login_win.geometry(f'{width}x{height}+{x}+{y}')

    # Main container
    main_frame = tk.Frame(login_win, bg=DARK)
    main_frame.pack(fill="both", expand=True)

    # Header
    header = tk.Frame(main_frame, bg=ACCENT, height=100)
    header.pack(fill="x", pady=(0, 30))
    header.pack_propagate(False)
    
    tk.Label(
        header, text="🏢 JOTHI HOLLOW BLOCKS",
        font=("Segoe UI", 20, "bold"),
        bg=ACCENT, fg="white"
    ).pack(expand=True)

    # Form Container
    form_frame = tk.Frame(main_frame, bg=DARK)
    form_frame.pack(padx=40, pady=20, fill="both", expand=True)

    # Username
    tk.Label(form_frame, text="Username", 
             font=("Segoe UI", 11, "bold"),
             bg=DARK, fg="white").pack(anchor="w", pady=(0, 5))
    user_entry = tk.Entry(form_frame, font=("Segoe UI", 11), 
                          width=25, relief="flat", bg=BG_PANEL)
    user_entry.pack(pady=(0, 15), ipady=8, fill="x")

    # Password
    tk.Label(form_frame, text="Password",
             font=("Segoe UI", 11, "bold"),
             bg=DARK, fg="white").pack(anchor="w", pady=(0, 5))
    pass_entry = tk.Entry(form_frame, show="●", font=("Segoe UI", 11),
                          width=25, relief="flat", bg=BG_PANEL)
    pass_entry.pack(pady=(0, 25), ipady=8, fill="x")

    # Login Button
    login_btn = tk.Button(
        form_frame, text="LOGIN",
        bg=GREEN, fg="white",
        font=("Segoe UI", 12, "bold"),
        relief="flat", bd=0, cursor="hand2",
        command=login
    )
    login_btn.pack(fill="x", ipady=10)
    
    # Hover effect
    def on_enter(e):
        login_btn.config(bg="#229954")
    def on_leave(e):
        login_btn.config(bg=GREEN)
    login_btn.bind("<Enter>", on_enter)
    login_btn.bind("<Leave>", on_leave)

    login_win.mainloop()

# ================= START =================
main_login()

