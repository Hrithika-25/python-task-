# 3. Function to find length of a string without using len()

def string_length(text):
    count = 0
    for char in text:
        count += 1
    return count

s = input("Enter a string: ")
print("Length of string:", string_length(s))