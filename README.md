# Campus library manager

Run `python3 main.py` from this folder. The demo creates two members and three items in memory. It shows borrowing, rejected requests, returns and fees.

## Reflections

### 1. How do the item classes share behaviour?

The `LibraryItem` parent class manages common attributes such as title, item ID and availability. It also maintains a shared item counter, provides methods for marking items as borrowed or returned, and declares the abstract `late_fee()` method.

The `Book`, `Magazine` and `DVD` classes inherit this behaviour from `LibraryItem`. They use `super().__init__()` to initialize common attributes, then set their own specific attributes, such as author, issue number or duration.

Inheritance reduces code duplication, improves maintainability and follows the DRY (Don’t Repeat Yourself) principle.

### 2. How does the demo calculate different late fees using a single loop?

The program uses polymorphism to calculate different late fees through a single loop. Each child class overrides `late_fee()` and calculates the fee using its own daily rate.

When the loop calls `item.late_fee(3)`, Python selects the implementation based on the object’s class at runtime. The book costs Rs 6, the magazine Rs 3 and the DVD Rs 15 for three days late. The loop needs no explicit type checks or `if-else` conditions.

We can add a new item type, such as an audiobook, by implementing `late_fee()` and adding an instance to the list. The existing loop stays unchanged.

### 3. How does the program keep loan records consistent and prevent invalid operations?

The program uses encapsulation to protect item availability and members’ borrowing records through the private attributes `__available` and `__borrowed`.

The `borrow()` and `return_item()` methods keep the item’s availability and the member’s borrowed list in sync. Before lending an item, the program checks its availability and the member’s borrowing limit. On return, it verifies that the member borrowed the item and calculates the fee before changing either record. If the calculation fails, the loan remains intact.

Invalid actions raise a `ValueError`. The `try-except` blocks in `main.py` catch that exception, display a helpful message and allow the demo to continue.

The `borrowed_titles()` method uses a list comprehension to return a fresh list of titles. Changing that list leaves the member’s borrowing records untouched.
