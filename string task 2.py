input_string ="python"
count = 0
string = input_string.lower()
for vowel in string:
    if vowel == 'a' or vowel == 'e' or vowel == 'i' or vowel == 'o' or vowel == 'u' :
        count+=1
if count == 0:
    print('No vowels found')
else:
    print('output is:' + str(count))