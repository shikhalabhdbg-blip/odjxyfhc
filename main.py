
user_input = int(input("Enter a number to find all odd numbers below it: "))
odd_numbers = [num for num in range(user_input) if num % 2 != 0]

print("Odd numbers list:", odd_numbers)
print("-" * 50)
fruits = ["apple", "banana", "cherry", "mango", "strawberry"]

capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Original fruits list:", fruits)
print("Updated fruits list: ", capitalized_fruits)