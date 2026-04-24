import sys

# ---------------------- Workers/Customers system ---------------------- #
class Person:
    def __init__(self, name):
        self._name = name


class Worker(Person):
    def __init__(self, name, pay):
        super().__init__(name)
        self._pay = float(pay)

    @property
    def pay(self): return self._pay

    @pay.setter
    def pay(self, new_pay):
        try: self._pay = float(new_pay)
        except ValueError: print("Incorrect pay format, pay hasn't changed.")

    def display_about(self):
        print(f"Name: {self._name}")
        print(f"Pay: {self._pay:.2f}")


class Customer(Person):
    def __init__(self, name):
        super().__init__(name)
        self._order = []

    def order_dish(self, dish_name):
        if dish_name in Restaurant._menu._dishes:
            self._order.append(Restaurant._menu._dishes[dish_name])
            # Removed the print here to keep the console clean during loading
        else: print(f"{dish_name} is not on the menu.")

    def check_please(self):
        total = sum(dish._price for dish in self._order)
        all_dishes = ", ".join(dish._name for dish in self._order)
        print(f"*----------------------------------*\n"
              f"{self._name} is leaving\n"
              f"their order was: {all_dishes}\n"
              f"and they paid a total: {total:.2f} Eur\n"
              f"*----------------------------------*\n")
        Restaurant._ledger[str(len(Restaurant._ledger)+1)] = f"{self._name}, {total:.2f} Eur"
        Restaurant._customers.pop(self._name)

# ---------------------- Restaurant system ---------------------- #
class Dish:
    def __init__(self, name, price):
        self._name = name
        self._price = float(price)

    @property
    def price(self): return self._price

    @price.setter
    def price(self, new_price):
        try: self._price = float(new_price)
        except ValueError: print("Incorrect price format.")


class Restaurant:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._menu = Menu()
            cls._instance._customers = {}
            cls._instance._workers = {}
            cls._instance._ledger = {}
        return cls._instance

    def hire_workers(self, name, pay):
        self._workers[name] = Worker(name, pay)
        print(f"{name} has been hired!")

    def customer_arrived(self, name):
        self._customers[name] = Customer(name)
        print(f"{name} has entered the restaurant!")

    def display_workers(self):
        print("              Workers:\n|-------------------------------------|")
        for i, (name, w) in enumerate(self._workers.items(), 1):
            print(f"{i}.  {name}, {w._pay:.2f} Eur/h")
        print("|-------------------------------------|\n")

    def display_customers(self):
        print("          Current Customers:\n|-------------------------------------|")
        for i, (name, c) in enumerate(self._customers.items(), 1):
            dishes = ", ".join(d._name for d in c._order)
            print(f"{i}.  {name}: {dishes}")
        print("|-------------------------------------|\n")

    def display_ledger(self):
        print("              Ledger:\n$~-~$~-~$~-~$~-~$~-~$~-~$~-~$~-~$~-~$")
        for key, val in self._ledger.items(): print(f"{key}.  {val}")
        print("$~-~$~-~$~-~$~-~$~-~$~-~$~-~$~-~$~-~$\n")


class Menu:
    def __init__(self): self._dishes = {}
    def add_dish(self, name, price):
        self._dishes[name] = Dish(name, price)
        print(f"{name} has been added to the menu.")
    def remove_dish(self, name):
        if name in self._dishes: self._dishes.pop(name); print(f"{name} removed.")
    def display_menu(self):
        print("               MENU:\n/--------------------------------\\")
        for i, (name, dish) in enumerate(self._dishes.items(), 1):
            print(f"{i})  {name}, {dish._price:.2f} Eur")
        print("\\--------------------------------/\n")

#-------------------------------------------------------------
cust_id = 1
Restaurant = Restaurant()

def command(): return input("----------------------------------\nEnter your command: ")


def save():
    with open("data.txt", "w") as file:
        # 1. Customers
        file.write(f"{len(Restaurant._customers)}\n")
        for name, cust in Restaurant._customers.items():
            file.write(f"{name}, {' '.join(d._name for d in cust._order)}\n")
        # 2. Workers
        file.write(f"{len(Restaurant._workers)}\n")
        for name, w in Restaurant._workers.items():
            file.write(f"{name}, {w._pay:.2f}\n")
        # 3. Ledger
        file.write(f"{len(Restaurant._ledger)}\n")
        for k, v in Restaurant._ledger.items():
            file.write(f"{k}, {v}\n")
        # 4. Menu
        file.write(f"{len(Restaurant._menu._dishes)}\n")
        for name, dish in Restaurant._menu._dishes.items():
            file.write(f"{name}, {dish._price:.2f}\n")
    print("Data saved successfully.")


def open_rest():
    try:
        with open("data.txt", "r") as file:
            lines = [l.strip() for l in file.readlines() if l.strip()]
            if not lines: return

            ptr = 0
            # PRE-LOAD the structure so we can jump to the Menu first
            cust_count = int(lines[ptr]); ptr += 1
            cust_data = lines[ptr:ptr+cust_count]; ptr += cust_count

            work_count = int(lines[ptr]); ptr += 1
            work_data = lines[ptr:ptr+work_count]; ptr += work_count

            ledger_count = int(lines[ptr]); ptr += 1
            ledger_data = lines[ptr:ptr+ledger_count]; ptr += ledger_count

            menu_count = int(lines[ptr]); ptr += 1
            menu_data = lines[ptr:ptr+menu_count]

            # 1. Load Menu FIRST (so orders can be matched)
            for line in menu_data:
                n, p = line.split(", ", 1); Restaurant._menu.add_dish(n, p)
            # 2. Load Customers and Orders
            for line in cust_data:
                parts = line.split(", ", 1)
                Restaurant.customer_arrived(parts[0])
                if len(parts) > 1 and parts[1]:
                    for d in parts[1].split(): Restaurant._customers[parts[0]].order_dish(d)
            # 3. Load Workers
            for line in work_data:
                n, p = line.split(", ", 1); Restaurant.hire_workers(n, p)
            # 4. Load Ledger
            for line in ledger_data:
                k, v = line.split(", ", 1); Restaurant._ledger[k] = v

        print("Data loaded successfully.")
    except Exception as e: print(f"Load error: {e}")


def app_customer():
    begin = "1) New customer\n2) Edit existing customer\n3) Display all customers\n4) Checkout"
    print(begin)
    global cust_id
    while True:
        user = command()
        if user == "1":
            while True:
                name = input("Customer name: ")
                if not name: break
                elif name not in Restaurant._customers: Restaurant.customer_arrived(name)
                else: Restaurant.customer_arrived(f"Customer#{cust_id}"); cust_id += 1
            print(begin)
        elif user == "2":
            Restaurant.display_customers()
            name = input("Enter customer name: ")
            if name in Restaurant._customers:
                Restaurant._menu.display_menu()
                while True:
                    f = input("Order dish: ")
                    if not f: break
                    print(f"{name} has ordered a {f}.") # Confirmation moved here
                    Restaurant._customers[name].order_dish(f)
            print(begin)
        elif user == "3": Restaurant.display_customers()
        elif user == "4":
            Restaurant.display_customers()
            name = input("Enter name to checkout: ")
            if name in Restaurant._customers: Restaurant._customers[name].check_please()
            print(begin)
        elif not user: break


def app_workers():
    begin = "1) Hire worker\n2) Edit existing worker\n3) Display all workers"
    print(begin)
    while True:
        user = command()
        if user == "1":
            while True:
                name = input("Worker name: ")
                if not name: break
                try:
                    pay = float(input("Worker pay: "))
                    Restaurant.hire_workers(name, pay); break
                except ValueError: print("Please enter a valid number.")
        elif user == "2":
            Restaurant.display_workers()
            name = input("Enter worker name: ")
            if name in Restaurant._workers:
                val = input("New pay: ")
                if val: Restaurant._workers[name].pay = val
            print(begin)
        elif user == "3": Restaurant.display_workers()
        elif not user: break


def app_restaurant():
    begin = "1) Menu\n2) Check ledger"
    print(begin)
    while True:
        user = command()
        if user == "1": app_rest_menu(); print(begin)
        elif user == "2": Restaurant.display_ledger(); print(begin)
        elif not user: break


def app_rest_menu():
    begin = "1) Add new dish\n2) Edit dish\n3) Display all dishes\n4) Remove dish"
    print(begin)
    while True:
        user = command()
        if user == "1":
            name = input("Dish name: ")
            if name:
                try: price = float(input("Dish price: ")); Restaurant._menu.add_dish(name, price)
                except ValueError: print("Invalid price.")
        elif user == "2":
            Restaurant._menu.display_menu()
            name = input("Dish to edit: ")
            if name in Restaurant._menu._dishes:
                val = input("New price: ")
                if val: Restaurant._menu._dishes[name].price = val
        elif user == "3": Restaurant._menu.display_menu()
        elif user == "4":
            Restaurant._menu.display_menu()
            name = input("Dish to remove: ")
            Restaurant._menu.remove_dish(name)
        elif not user: break


def program_prologue():
    beginning = ("Welcome to Restaurant Management System\nTo use this program follow the prompts\n"
                 "* To go back simply press enter without typing anything in\n"
                 "Enter the corresponding number to navigate the menu\n"
                 "Enter (1) if you wish to open a new restaurant\n"
                 "Enter (2) if you have an existing restaurant")
    print(beginning)
    if command() == "2": open_rest()


def run_program():
    start = "Select an option:\n1) Customers\n2) Workers\n3) Restaurant\n4) Save to file\n5) Exit"
    while True:
        print(start)
        u = command()
        if u == "1": app_customer()
        elif u == "2": app_workers()
        elif u == "3": app_restaurant()
        elif u == "4": save()
        elif u == "5": sys.exit()

if __name__ == "__main__":
    program_prologue()
    run_program()