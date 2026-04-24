import json # Added for Save/Load
from tkinter import *
from datetime import datetime

class Program:
    def __init__(self, root):
        self.root = root
        self.root.title("RMS - Restaurant Management System")
        self.root.geometry("800x550") # Increased height slightly for new buttons
        self.root.minsize(800, 550)

        self.vcmd = (self.root.register(self.validate_pay), '%P')

        self.is_expanded_cust = False
        self.is_expanded_work = False
        self.is_expanded_rest = False

        self.customer_count = 1
        self.get_default_name = lambda: f"CUSTOMER #{self.customer_count}"

        self.order_items = {}
        self.saved_customers = []
        self.workers = []
        self.menu_items = {"PIZZA": 10.00, "SOUP": 5.00}
        self.ledger_entries = []

        self.current_editing_cust = None
        self.current_editing_worker = None
        self.current_editing_dish = None

        # --- SIDEBAR ---
        sidebar = Frame(self.root, width=200, bg="#f0f0f0", borderwidth=2, relief="groove")
        sidebar.pack(side=LEFT, fill=Y)
        sidebar.pack_propagate(False)

        Label(sidebar, text="TOOLBOX", font=("Arial", 12, "bold"), bg="#ddd").pack(fill=X, pady=5)

        # CUSTOMER
        self.cust_header = Button(sidebar, text="CUSTOMER ﹀", command=self.toggle_customer_menu, relief="flat", anchor="w")
        self.cust_header.pack(fill=X, padx=5)
        self.cust_menu_frame = Frame(sidebar, bg="#ffffff")
        self.btn_new = Button(self.cust_menu_frame, text="+ NEW", anchor="w", command=self.show_new_screen)
        self.btn_new.pack(fill=X, padx=20)
        self.btn_edit = Button(self.cust_menu_frame, text="/ EDIT", anchor="w", command=self.show_edit_screen)
        self.btn_edit.pack(fill=X, padx=20)
        self.btn_check = Button(self.cust_menu_frame, text="- CHECK", anchor="w", command=self.show_check_screen)
        self.btn_check.pack(fill=X, padx=20)

        # WORKERS
        self.work_header = Button(sidebar, text="WORKERS ﹀", command=self.toggle_worker_menu, relief="flat", anchor="w")
        self.work_header.pack(fill=X, padx=5)
        self.work_menu_frame = Frame(sidebar, bg="#ffffff")
        self.btn_hire = Button(self.work_menu_frame, text="+ HIRE", anchor="w", command=self.show_hire_screen)
        self.btn_hire.pack(fill=X, padx=20)
        self.btn_w_edit = Button(self.work_menu_frame, text="/ EDIT", anchor="w", command=self.show_worker_list_edit)
        self.btn_w_edit.pack(fill=X, padx=20)
        self.btn_fire = Button(self.work_menu_frame, text="- FIRE", anchor="w", command=self.show_fire_screen)
        self.btn_fire.pack(fill=X, padx=20)

        # RESTAURANT
        self.rest_header = Button(sidebar, text="RESTAURANT ﹀", command=self.toggle_rest_menu, relief="flat", anchor="w")
        self.rest_header.pack(fill=X, padx=5)
        self.rest_menu_frame = Frame(sidebar, bg="#ffffff")
        self.btn_menu = Button(self.rest_menu_frame, text="≡ MENU", anchor="w", command=self.show_menu_screen)
        self.btn_menu.pack(fill=X, padx=20)
        self.btn_ledger = Button(self.rest_menu_frame, text="▤ LEDGER", anchor="w", command=self.show_ledger_screen)
        self.btn_ledger.pack(fill=X, padx=20)

        # SYSTEM (Save/Load)
        Label(sidebar, text="SYSTEM", font=("Arial", 10, "bold"), bg="#ddd").pack(fill=X, pady=(20, 5))
        Button(sidebar, text="💾 SAVE DATA", command=self.save_to_file, bg="#e1f5fe").pack(fill=X, padx=10, pady=2)
        Button(sidebar, text="📂 LOAD DATA", command=self.load_from_file, bg="#e8f5e9").pack(fill=X, padx=10, pady=2)

        self.main_area = Frame(self.root, bg="white")
        self.main_area.pack(side=RIGHT, expand=True, fill=BOTH)

        self.show_new_screen()
        self.popup_box = Frame(self.root, bd=3, relief="solid", bg="white")
        self.confirm_box = Frame(self.root, bd=2, relief="solid", bg="#fff0f0")

        # --- SAVE / LOAD LOGIC ---
    def save_to_file(self):
        data = {
            "menu_items": self.menu_items,
            "saved_customers": self.saved_customers,
            "workers": self.workers,
            "ledger_entries": self.ledger_entries,
            "customer_count": self.customer_count
        }
        try:
            with open("restaurant_data.json", "w") as f:
                json.dump(data, f, indent=4)
            print("Data saved successfully.")
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_from_file(self):
        try:
            with open("restaurant_data.json", "r") as f:
                data = json.load(f)
                self.menu_items = data.get("menu_items", {})
                self.saved_customers = data.get("saved_customers", [])
                self.workers = data.get("workers", [])
                self.ledger_entries = data.get("ledger_entries", [])
                self.customer_count = data.get("customer_count", 1)
            self.show_menu_screen() # Refresh UI
            print("Data loaded successfully.")
        except FileNotFoundError:
            print("No save file found.")
        except Exception as e:
            print(f"Error loading data: {e}")

    # --- HELPERS ---
    def validate_pay(self, P):
        if P == "": return True
        try:
            if all(c.isdigit() or c == '.' for c in P):
                if P.count('.') <= 1:
                    if "." in P:
                        if len(P.split(".")[1]) <= 2: return True
                        else: return False
                    return True
            return False
        except: return False

    def update_sidebar_highlight(self, active_btn):
        btns = [self.btn_new, self.btn_edit, self.btn_check, self.btn_hire, self.btn_w_edit, self.btn_fire, self.btn_menu, self.btn_ledger]
        for b in btns: b.config(bg="SystemButtonFace")
        if active_btn in btns: active_btn.config(bg="#d0d0d0")

    # --- SIDEBAR TOGGLES ---
    def toggle_customer_menu(self):
        if self.is_expanded_cust: self.cust_menu_frame.pack_forget()
        else: self.cust_menu_frame.pack(after=self.cust_header, fill=X)
        self.is_expanded_cust = not self.is_expanded_cust
        self.cust_header.config(text="CUSTOMER " + ("﹀" if not self.is_expanded_cust else "︿"))

    def toggle_worker_menu(self):
        if self.is_expanded_work: self.work_menu_frame.pack_forget()
        else: self.work_menu_frame.pack(after=self.work_header, fill=X)
        self.is_expanded_work = not self.is_expanded_work
        self.work_header.config(text="WORKERS " + ("﹀" if not self.is_expanded_work else "︿"))

    def toggle_rest_menu(self):
        if self.is_expanded_rest: self.rest_menu_frame.pack_forget()
        else: self.rest_menu_frame.pack(after=self.rest_header, fill=X)
        self.is_expanded_rest = not self.is_expanded_rest
        self.rest_header.config(text="RESTAURANT " + ("﹀" if not self.is_expanded_rest else "︿"))

    # --- MENU LOGIC ---
    def show_menu_screen(self):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_menu)
        Label(self.main_area, text="RESTAURANT MENU", font=("Arial", 10), bg="#eee").pack(fill=X)
        btn_bar = Frame(self.main_area, bg="white"); btn_bar.pack(fill=X, padx=10, pady=10)
        Button(btn_bar, text="+ ADD DISH", command=self.show_dish_popup).pack(side=LEFT)

        header = Frame(self.main_area, bg="white"); header.pack(fill=X, padx=10)
        Label(header, text="Dish Name", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        Label(header, text="Price", width=15, relief="solid", anchor="w", padx=5).pack(side=LEFT)

        for name, price in self.menu_items.items():
            row = Frame(self.main_area, bg="white"); row.pack(fill=X, padx=10)
            Label(row, text=name, width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Label(row, text=f"{float(price):.2f} Eur", width=15, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Button(row, text="Edit", command=lambda n=name, p=price: self.show_dish_popup(n, p)).pack(side=LEFT, padx=2)
            Button(row, text="X", fg="red", command=lambda n=name: self.ask_confirm_delete_dish(n)).pack(side=LEFT)

    def show_dish_popup(self, old_name=None, old_price=None):
        self.popup_box.place(relx=0.5, rely=0.5, anchor=CENTER, width=300, height=220)
        self.popup_box.grab_set()
        for w in self.popup_box.winfo_children(): w.destroy()
        self.current_editing_dish = old_name

        Label(self.popup_box, text="DISH DETAILS", font=("Arial", 10, "bold")).pack(pady=5)
        Label(self.popup_box, text="Name:", anchor="w").pack(fill=X, padx=20)
        self.dish_name_entry = Entry(self.popup_box)
        if old_name: self.dish_name_entry.insert(0, old_name)
        self.dish_name_entry.pack(fill=X, padx=20, pady=2)
        self.dish_name_entry.bind("<KeyRelease>", lambda e: self.check_dish_done_btn())

        Label(self.popup_box, text="Price (Eur):", anchor="w").pack(fill=X, padx=20)
        self.dish_price_entry = Entry(self.popup_box, validate="key", validatecommand=self.vcmd)
        if old_price is not None: self.dish_price_entry.insert(0, f"{float(old_price):.2f}")
        self.dish_price_entry.pack(fill=X, padx=20, pady=2)
        self.dish_price_entry.bind("<KeyRelease>", lambda e: self.check_dish_done_btn())

        f_btns = Frame(self.popup_box); f_btns.pack(side=BOTTOM, anchor="se", padx=10, pady=10)
        Button(f_btns, text="Cancel", command=self.hide_popup).pack(side=LEFT, padx=5)
        self.dish_done_btn = Button(f_btns, text="Done", command=lambda: self.save_dish(self.dish_name_entry.get(), self.dish_price_entry.get()))
        self.dish_done_btn.pack(side=LEFT)
        self.check_dish_done_btn()

    def check_dish_done_btn(self):
        if self.dish_name_entry.get().strip() and self.dish_price_entry.get().strip():
            self.dish_done_btn.config(state=NORMAL, bg="lightgreen")
        else:
            self.dish_done_btn.config(state=DISABLED, bg="#cccccc")

    def save_dish(self, name, price):
        try:
            f_price = float(price)
            if self.current_editing_dish and self.current_editing_dish in self.menu_items:
                if self.current_editing_dish != name:
                    for cust in self.saved_customers:
                        if self.current_editing_dish in cust['items_simple']:
                            qty = cust['items_simple'].pop(self.current_editing_dish)
                            cust['items_simple'][name] = qty
                del self.menu_items[self.current_editing_dish]
            self.menu_items[name] = f_price
            self.hide_popup(); self.show_menu_screen()
        except: pass

    def ask_confirm_delete_dish(self, name):
        self.confirm_box.place(relx=0.5, rely=0.5, anchor=CENTER, width=250, height=100)
        self.confirm_box.grab_set()
        for w in self.confirm_box.winfo_children(): w.destroy()
        Label(self.confirm_box, text=f"Delete {name}?", bg="#fff0f0", font=("Arial", 10, "bold")).pack(pady=10)
        bf = Frame(self.confirm_box, bg="#fff0f0"); bf.pack()

        def do_delete():
            self.menu_items.pop(name)
            for cust in self.saved_customers:
                if name in cust['items_simple']:
                    del cust['items_simple'][name]
            self.close_confirm_box()
            self.show_menu_screen()

        Button(bf, text="YES", bg="#ffcccc", width=8, command=do_delete).pack(side=LEFT, padx=5)
        Button(bf, text="NO", width=8, command=self.close_confirm_box).pack(side=LEFT, padx=5)

    # --- LEDGER LOGIC ---
    def show_ledger_screen(self):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_ledger)
        Label(self.main_area, text="TRANSACTION LEDGER", font=("Arial", 10), bg="#eee").pack(fill=X)
        header = Frame(self.main_area, bg="white"); header.pack(fill=X, padx=10, pady=5)
        Label(header, text="Date/Time", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        Label(header, text="Customer", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        Label(header, text="Paid Amount", width=15, relief="solid", anchor="w", padx=5).pack(side=LEFT)

        for entry in self.ledger_entries:
            row = Frame(self.main_area, bg="white"); row.pack(fill=X, padx=10)
            Label(row, text=entry['time'], width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Label(row, text=entry['name'], width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Label(row, text=f"{float(entry['amount']):.2f} Eur", width=15, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Button(row, text="X", fg="white", bg="red", command=lambda e=entry: self.ask_confirm_delete_ledger(e)).pack(side=LEFT, padx=5)

    def ask_confirm_delete_ledger(self, entry):
        self.confirm_box.place(relx=0.5, rely=0.5, anchor=CENTER, width=250, height=100)
        self.confirm_box.grab_set()
        for w in self.confirm_box.winfo_children(): w.destroy()
        Label(self.confirm_box, text="Delete record?", bg="#fff0f0", font=("Arial", 10, "bold")).pack(pady=10)
        bf = Frame(self.confirm_box, bg="#fff0f0"); bf.pack()
        Button(bf, text="YES", bg="#ffcccc", width=8, command=lambda: [self.ledger_entries.remove(entry), self.close_confirm_box(), self.show_ledger_screen()]).pack(side=LEFT, padx=5)
        Button(bf, text="NO", width=8, command=self.close_confirm_box).pack(side=LEFT, padx=5)

    # --- CUSTOMER CALCULATIONS & CHECKOUT ---
    def calculate_bill(self, items_dict):
        total = 0.0
        for dish_name, qty in items_dict.items():
            price = self.menu_items.get(dish_name, 0.0)
            total += (float(price) * qty)
        return total

    def checkout_customer(self, cust_dict):
        final_bill = self.calculate_bill(cust_dict['items_simple'])
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.ledger_entries.append({"name": cust_dict['name'], "amount": final_bill, "time": now})
        self.saved_customers.remove(cust_dict)
        self.show_check_screen()

    # --- CUSTOMER SCREENS ---
    def render_customer_table(self, mode):
        Label(self.main_area, text="Customer List", font=("Arial", 10), bg="#eee").pack(fill=X)
        header = Frame(self.main_area, bg="white"); header.pack(fill=X, padx=5, pady=5)
        Label(header, text="Name", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        Label(header, text="Current Bill (Live)", width=30, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        for c in self.saved_customers:
            live_bill = self.calculate_bill(c['items_simple'])
            row = Frame(self.main_area, bg="white"); row.pack(fill=X, padx=5)
            Label(row, text=c['name'], width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Label(row, text=f"{live_bill:.2f} Eur", width=30, relief="solid", anchor="w", padx=5).pack(side=LEFT)

            if mode == "edit":
                Button(row, text="Edit", command=lambda x=c: self.show_new_screen(x)).pack(side=LEFT, padx=2)
                Button(row, text="X", fg="red", command=lambda x=c: self.ask_confirm_delete(x)).pack(side=LEFT)
            else:
                btn_state = NORMAL if c['items_simple'] else DISABLED
                Button(row, text="checkout", state=btn_state, command=lambda x=c: self.checkout_customer(x)).pack(side=LEFT, padx=2)

    def save_customer(self):
        n = self.name_entry.get()
        s = {i: d[1].get() for i, d in self.order_items.items()}
        if self.current_editing_cust:
            idx = self.saved_customers.index(self.current_editing_cust)
            self.saved_customers[idx] = {"name": n, "items_simple": s}
        else:
            self.saved_customers.append({"name": n, "items_simple": s})
            self.customer_count += 1
        self.show_edit_screen()

    # --- WORKER METHODS ---
    def show_hire_screen(self, worker_data=None):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_w_edit if worker_data else self.btn_hire)
        self.current_editing_worker = worker_data
        Label(self.main_area, text="WORKER INFO", font=("Arial", 10), bg="#eee").pack(fill=X)
        Label(self.main_area, text="NAME", anchor="w", bg="white").pack(fill=X, padx=20, pady=(10, 0))
        self.w_name_entry = Entry(self.main_area, font=("Arial", 12))
        if worker_data: self.w_name_entry.insert(0, worker_data['name'])
        self.w_name_entry.pack(fill=X, padx=20, pady=5); self.w_name_entry.bind("<KeyRelease>", lambda e: self.check_worker_done_btn())
        Label(self.main_area, text="PAY", anchor="w", bg="white").pack(fill=X, padx=20, pady=(10, 0))
        pf = Frame(self.main_area, bg="white"); pf.pack(fill=X, padx=20)
        self.w_pay_entry = Entry(pf, font=("Arial", 12), width=15, validate="key", validatecommand=self.vcmd)
        if worker_data: self.w_pay_entry.insert(0, f"{float(worker_data['pay']):.2f}")
        self.w_pay_entry.pack(side=LEFT, pady=5); self.w_pay_entry.bind("<KeyRelease>", lambda e: self.check_worker_done_btn())
        Label(pf, text="Eur/h", font=("Arial", 12), bg="white").pack(side=LEFT, padx=5)
        self.w_done_btn = Button(self.main_area, text="DONE", width=10, command=self.save_worker); self.w_done_btn.pack(side=LEFT, padx=20, pady=20)
        self.check_worker_done_btn()

    def check_worker_done_btn(self):
        if self.w_name_entry.get().strip() and self.w_pay_entry.get().strip(): self.w_done_btn.config(state=NORMAL, bg="lightgreen")
        else: self.w_done_btn.config(state=DISABLED, bg="#cccccc")

    def save_worker(self):
        n, p = self.w_name_entry.get(), float(self.w_pay_entry.get() or 0)
        if self.current_editing_worker:
            idx = self.workers.index(self.current_editing_worker)
            self.workers[idx] = {"name": n, "pay": p}
        else: self.workers.append({"name": n, "pay": p})
        self.show_worker_list_edit()

    def show_worker_list_edit(self):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_w_edit); self.render_worker_table(mode="edit")

    def show_fire_screen(self):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_fire); self.render_worker_table(mode="fire")

    def render_worker_table(self, mode):
        Label(self.main_area, text="Worker List", font=("Arial", 10), bg="#eee").pack(fill=X)
        header = Frame(self.main_area, bg="white"); header.pack(fill=X, padx=5, pady=5)
        Label(header, text="Name", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        Label(header, text="Pay", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
        for w in self.workers:
            row = Frame(self.main_area, bg="white"); row.pack(fill=X, padx=5)
            Label(row, text=w['name'], width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            Label(row, text=f"{float(w['pay']):.2f} Eur/h", width=20, relief="solid", anchor="w", padx=5).pack(side=LEFT)
            if mode == "edit": Button(row, text="Edit", command=lambda x=w: self.show_hire_screen(x)).pack(side=LEFT, padx=2)
            elif mode == "fire": Button(row, text="FIRE", fg="white", bg="red", command=lambda x=w: self.ask_fire_worker(x)).pack(side=LEFT, padx=2)

    def ask_fire_worker(self, worker):
        self.confirm_box.place(relx=0.5, rely=0.5, anchor=CENTER, width=250, height=100)
        self.confirm_box.grab_set()
        for w in self.confirm_box.winfo_children(): w.destroy()
        Label(self.confirm_box, text=f"Fire {worker['name']}?", bg="#fff0f0", font=("Arial", 10, "bold")).pack(pady=10)
        bf = Frame(self.confirm_box, bg="#fff0f0"); bf.pack()
        Button(bf, text="YES", bg="#ffcccc", width=8, command=lambda: [self.workers.remove(worker), self.close_confirm_box(), self.show_fire_screen()]).pack(side=LEFT, padx=5)
        Button(bf, text="NO", width=8, command=self.close_confirm_box).pack(side=LEFT, padx=5)

    # --- OTHER UI METHODS ---
    def show_new_screen(self, existing_data=None):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_new)
        self.current_editing_cust = existing_data
        Label(self.main_area, text="INFO / EDIT", font=("Arial", 10), bg="#eee").pack(fill=X)
        Label(self.main_area, text="NAME", anchor="w", bg="white").pack(fill=X, padx=20, pady=(10, 0))
        dn = existing_data['name'] if existing_data else self.get_default_name()
        self.name_entry = Entry(self.main_area, font=("Arial", 12), fg="black" if existing_data else "grey")
        self.name_entry.insert(0, dn); self.name_entry.pack(fill=X, padx=20, pady=5)
        self.name_entry.bind("<FocusIn>", lambda e: self.clear_placeholder()); self.name_entry.bind("<FocusOut>", lambda e: self.restore_placeholder())
        Label(self.main_area, text="ORDER", anchor="w", bg="white").pack(fill=X, padx=20, pady=(10, 0))
        self.order_frame = Frame(self.main_area, bd=1, relief="solid", bg="white")
        self.order_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        self.add_btn = Button(self.order_frame, text="+ ADD", relief="flat", fg="blue", command=self.show_popup)
        self.add_btn.place(relx=1.0, rely=1.0, anchor="se", x=-10, y=-10)
        self.done_btn = Button(self.main_area, text="DONE", width=10, command=self.save_customer); self.done_btn.pack(side=LEFT, padx=20, pady=10)
        self.order_items = {}
        if existing_data:
            for i, q in existing_data['items_simple'].items(): self.create_new_order_row(i, q)
        self.check_done_button()

    def show_edit_screen(self):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_edit); self.render_customer_table(mode="edit")

    def show_check_screen(self):
        for widget in self.main_area.winfo_children(): widget.destroy()
        self.update_sidebar_highlight(self.btn_check); self.render_customer_table(mode="check")

    def ask_confirm_delete(self, c_dict):
        self.confirm_box.place(relx=0.5, rely=0.5, anchor=CENTER, width=250, height=100)
        self.confirm_box.grab_set()
        for w in self.confirm_box.winfo_children(): w.destroy()
        Label(self.confirm_box, text=f"Delete {c_dict['name']}?", bg="#fff0f0", font=("Arial", 10, "bold")).pack(pady=10)
        bf = Frame(self.confirm_box, bg="#fff0f0"); bf.pack()
        Button(bf, text="YES", bg="#ffcccc", width=8, command=lambda: [self.saved_customers.remove(c_dict), self.close_confirm_box(), self.show_edit_screen()]).pack(side=LEFT, padx=5)
        Button(bf, text="NO", width=8, command=self.close_confirm_box).pack(side=LEFT, padx=5)

    def show_popup(self):
        self.popup_box.place(relx=0.5, rely=0.5, anchor=CENTER, width=400, height=300)
        self.popup_box.grab_set()
        for w in self.popup_box.winfo_children(): w.destroy()
        Button(self.popup_box, text="X", command=self.hide_popup, relief="flat", font=("Arial", 12, "bold")).pack(anchor="e", padx=5)
        for dish in self.menu_items.keys(): self.add_popup_item(dish)

    def add_popup_item(self, name):
        row = Frame(self.popup_box, bg="white", pady=5); row.pack(fill=X, padx=20)
        Label(row, text=name, font=("Arial", 10, "bold"), bd=1, relief="solid", width=12).pack(side=LEFT)
        q = IntVar(value=1)
        Button(row, text="ADD", bg="#eee", bd=1, relief="solid", command=lambda: [self.update_order(name, q.get()), self.hide_popup()]).pack(side=RIGHT, padx=5)
        Button(row, text="-", width=2, command=lambda: q.set(max(1, q.get()-1))).pack(side=RIGHT)
        Label(row, textvariable=q, bg="white", width=3).pack(side=RIGHT)
        Button(row, text="+", width=2, command=lambda: q.set(q.get()+1)).pack(side=RIGHT)

    def update_order(self, name, qty):
        if name in self.order_items: self.order_items[name][1].set(self.order_items[name][1].get() + qty)
        else: self.create_new_order_row(name, qty)
        self.check_done_button()

    def create_new_order_row(self, name, qty):
        row = Frame(self.order_frame, bg="white"); row.pack(fill=X, padx=10, pady=2)
        Label(row, text=name, bg="white", font=("Arial", 10)).pack(side=LEFT)
        v = IntVar(value=qty)
        def dec():
            if v.get() - 1 <= 0:
                self.order_items[name][2].destroy(); row.destroy(); del self.order_items[name]; self.check_done_button()
            else: v.set(v.get() - 1)
        Button(row, text="-", width=2, command=dec).pack(side=RIGHT)
        Label(row, textvariable=v, bg="white", width=3).pack(side=RIGHT)
        Button(row, text="+", width=2, command=lambda: v.set(v.get()+1)).pack(side=RIGHT)
        d = Frame(self.order_frame, height=1, bg="#eee"); d.pack(fill=X, padx=5)
        self.order_items[name] = [row, v, d]

    def hide_popup(self): self.popup_box.grab_release(); self.popup_box.place_forget()
    def close_confirm_box(self): self.confirm_box.grab_release(); self.confirm_box.place_forget()
    def check_done_button(self): self.done_btn.config(state=NORMAL if self.order_items else DISABLED, bg="lightgreen" if self.order_items else "#cccccc")
    def clear_placeholder(self):
        if self.name_entry.get() == self.get_default_name(): self.name_entry.delete(0, END)
    def restore_placeholder(self):
        if not self.name_entry.get(): self.name_entry.insert(0, self.get_default_name())

if __name__ == "__main__":
    root = Tk()
    app = Program(root)
    root.mainloop()