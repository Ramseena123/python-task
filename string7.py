text = "Hello World"

words = text.split()
result = ""

for word in words:
    result += word[::-1] + " "

#print(result.strip())
print(result)