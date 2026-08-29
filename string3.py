#s="madam"
s=input("enter a string :")
#s = s.casefold()
rev_str = reversed(s)
if list(s) == list(rev_str):
   print("The string is a palindrome.")
else:
   print("The string is not a palindrome.")



