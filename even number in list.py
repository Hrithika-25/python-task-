# 8. Program to count even numbers in a list

numbers = [1, 2, 3, 4, 5, 6, 8, 10]

count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1

print("Count of even numbers:", count)