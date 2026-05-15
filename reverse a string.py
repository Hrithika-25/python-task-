# 6. Recursive function to reverse a string

def reverse_string(text):
    if text == "":
        return text
    else:
        return reverse_string(text[1:]) + text[0]

s = input("Enter a string: ")
print("Reversed string:", reverse_string(s))