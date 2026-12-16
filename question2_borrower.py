borrower = ("John Doe", "B1023", "2025-10-15")

print("Borrower information:")
print(borrower)

try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("\nModification error:", error)

print("\nNumber of borrower details:", len(borrower))

print("\nIndividual borrower details:")
for detail in borrower:
    print(detail)

print("\nOriginal borrower tuple:", borrower)
