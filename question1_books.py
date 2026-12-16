
# CS 1101 - Unit 5 Assignment
# Question 1: Managing the Library Book Collection

# Step 1: Create a list of book titles
books = [
    "The Alchemist",
    "1984",
    "Moby Dick",
    "Pride and Prejudice"
]

print("Original book collection:")
print(books)

# Step 2: Add two more books
books.append("Atomic Habits")
books.append("The Hobbit")

print("\nAfter adding two books:")
print(books)

# Step 3: Remove the damaged book
books.remove("Moby Dick")

print("\nAfter removing the damaged book:")
print(books)

# Step 4: Sort the books alphabetically
books.sort()

print("\nFinal book collection (alphabetical order):")
for book in books:
    print(book)
