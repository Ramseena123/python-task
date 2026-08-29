a=input("enter a string:")
b=""
for i in a:
   b = i+b
print("reversed string is:",b)


def reverse_string(s):
   rev = ""
   for i in s:
      rev = i + rev
   return rev
a=input("enter a string:")
print("revered string is",reverse_string(a))
