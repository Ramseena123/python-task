text="This is is a test test"
words=text.split()
result=[]
for word in words:
    if word not in result:
        result.append(word)
print(" ".join(result))