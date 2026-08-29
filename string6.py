s="hello"
result=""
for ch in s:
    if ch in "aeiouAEIOU":
        result+="*"
    else:
        result+=ch
print(result)

