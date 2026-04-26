
# Coursework Report: Restaurant Management System


### Student: Liutauras Labanauskas


##### GitHub: 
*https://github.com/LiutasL/Restaurant-Management_System*


### Introduction

The **Restaurant Management System** (or **RMS**) is a tool that allows restaurant owners to easily handle the restaurant's daily operations. The program was written using a **Object-Oriented Programming** language called **Python**. 


#### How To Run The Program:

After downloading and unzipping the repository from my included GitHub link you will see **"RMS.py"** which is the code that runs the whole app and if you wish to run the app without needing to look at the code you can simply go to *.\Restaurant Management System\dist\RMS\RMS.exe*

#### How To Use The Program:

When running the **RMS.exe** program you will be greeted with a command-line based application. 

> The program is quite simple: 
> - To interact simply type in one of the given options *(for example: when starting the application you will be asked if you wish to open a new restaurant or if you have an existing restaurant, so if this is your **first time** using this application, or if you haven't saved a single time yet, then type in **1** and **enter** to continue, otherwise type in **2**)*.
>
> - If you ever wish to go back press ***enter*** without typing anything in.
>
> - The whole program is very straight forward, all you have to do is read what is being asked of you in the program.


## Code Analysis

Inside the **RMS.py** file you will find what makes the application tick.
Here are some snippets of the code that might help you understand the ***4 OOP pillars***:

### Polymorphism

Polymorphism allows different objects to be treated as instances of the same general class, even if they behave differently.

> An example of this would be, even though both classes Workers and Customers are types of People, both of them do different things. For example: the customer can order food and leave, the worker can only get hired, work and get paid, even though they both do very different things, they both are treated as People.

### Abstraction

Abstraction is used to hide complex calculations and details and only shows the necessary features of an object.
I can explain this better with an example from my code:
```python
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
```

Even though this seems like a scary piece of code, all of this makes everything easier because after this you can write:

```python
Restaurant._customers[name].check_please()
```

This calculates the total sum of the customer's order, gives you the information of everything you need to know about them, adds them to the ledger and deletes them from the current customers list.

### Inheritance

Inheritance allows a class to derive attributes and methods from another class, promoting code reusability.
Both **Worker** and **Customer** inherit from Person. This ensures they both have a name attribute while allowing them to define their own specific data *(pay for workers, orders for customers)*.

```python
class Person:
    def __init__(self, name):
        self._name = name
```

Here we give the person a name

```python
class Worker(Person):
    def __init__(self, name, pay):
        super().__init__(name)
        self._pay = float(pay)
```

And here we inherit the name from the person while also giving the worker an attribute pay

### Encapsulation

Encapsulation restricts direct access to some components to prevent accidental or incorrect modification.
I used **protected** attributes *(starting with _ )* and Python's **@property** decorators. This ensures that values like **_Price** or **_Pay** can only be modified through logic that validates the input, otherwise it would tell the user that incorrect modifications has been applied and the request for change has been denied.

```python
@price.setter
def price(self, new_price):
    try:
        self._price = float(new_price)
    except ValueError:
        print("Incorrect price format.")
```

### Composition

Composition is when one object owns another.

>*If the parent dies, the child object that lives inside the parent also dies*.

I used it to make the Restaurant own the **Menu()**, I chose this specifically so that I wouldn't need to make a second **Singleton Pattern**

```python
class Restaurant:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._menu = Menu() # <----------- Composition
            cls._instance._customers = {}
            cls._instance._workers = {}
            cls._instance._ledger = {}
        return cls._instance
``` 

### Aggregation

Aggregation is when an object has a reference to another.

>*If the parent dies, the child object lives on because it has it's own lifecycle*

I used it to make everything accessible through Restaurant, I chose this because when making the **Command Line Interface (CLI)** it looked a lot more easier to understand for me.

```python
class Restaurant:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._menu = Menu()
            cls._instance._customers = {} # <----------------------\ 
            cls._instance._workers = {} # <----------- Aggregation |
            cls._instance._ledger = {} # <-------------------------/ 
        return cls._instance
``` 

### Design Patterns

I used the **Singleton Pattern** for the Restaurant class, which allows me to have only **one** object of that class at **all** times.
My restaurant application should only ever have one active ***Restaurant*** instance managing the menu, the workers, and the ledger at one time. I used a **Singleton Pattern** because the program was developed with the intention of only **one** restaurant management at a time.

```python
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
```

### Unit Testing
I developed a suite of unit tests using Python's unittest library.

These tests ensure that the core logic of the restaurant remains functional after any code changes.

They can be found at ***.\Restaurant Management System\unittesting.py***


## Results and Summary

* This management system program helps you to keep track of customers and their order, workers and menu
* If you want you can also find the restaurant's ledger which can help you keep track of the income side of your restaurant
* The hardest part to do was implementing the Command Line Interface (CLI) for the user. It was tedious and annoying to "connect" everything together and make the whole app work like going back to the menu before and making sure the user doesn't accidentally crash the program.

The development of **RMS** demonstrated how can a **Object-Oriented Programming** language be used in organizing real-world data, while also making the task: **"keeping track of everything"** a lot more easier.

The logical next step towards refining and making this application even better would be making a **GUI**. 

>I have included a *prototype* of how could the **GUI** version of this application could look like. Please note that it was made with the help of **Artificial Intelligence** ***"Gemini"***. 