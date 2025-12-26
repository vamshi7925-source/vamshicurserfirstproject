number = int(input("Enter a number between 1 and 20 for multiplication table: "))
if 1 <= number <= 20:
    print(f"Multiplication Table for {number}:")
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")
else:
    print("Please enter a valid number between 1 and 20.")
