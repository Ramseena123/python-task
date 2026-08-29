def reverse_string(s):
    rev = ""
    for i in s:
        rev = i + rev
    return rev
print("hello")
print(reverse_string("hello"))