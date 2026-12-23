from models import Book, DVD, LibraryItem, Magazine, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 5)
dvd = DVD("Inception", 3, 148)
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

print("Borrowing")
try:
    alice.borrow(book)
    print("Alice borrowed:", alice.borrowed_titles())
    bob.borrow(book)
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.borrow(magazine)
    print("Bob borrowed:", bob.borrowed_titles())
    bob.borrow(dvd)
except ValueError as e:
    print("Could not borrow:", e)

print("\nReturns")
try:
    bob.return_item(book)
except ValueError as e:
    print("Could not return:", e)

try:
    fee = alice.return_item(book, days_late=3)
    print("Alice returned the book 3 days late. Fee: Rs", fee)
    fee = bob.return_item(magazine)
    print("Bob returned the magazine on time. Fee: Rs", fee)
except ValueError as e:
    print("Could not return:", e)

print("\nFees for 3 days late")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> Rs", item.late_fee(3))
print("Total items created:", LibraryItem.total_items)

print("\nAvailability after return")
try:
    print(book.__available)
except AttributeError:
    print("Direct access to __available failed (AttributeError).")
print("Book available:", book.is_available())
