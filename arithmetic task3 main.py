num1=int(input("enter  first number:"))
num2=int(input("enter second number:"))
print("Arithmetic operator")
print("addition",num1 +num2)
print("substraction",num1-num2)
print("multiplication",num1*num2)
print("Division:", num1 / num2 if num2 != 0 else "Cannot divide by zero")
print("Modulus:", num1% num2 if num2 != 0 else "Undefined")
print("Floor Division:", num1 // num2 if num2 != 0 else "Undefined")
print("Relational operators")
print("num1==num2",num1==num2)
print("num1<=num2",num1<=num2)
print("num1>=num2",num1>=num2)
print("num1!=num2",num1!=num2)
print("logical oprator")
print("num1>0 and num2>0",num1>0 and num2>0)
print("num1<0 or num2<0",num1<0 or num2<0)
print("num1<0 xor num2<0",num1<0 ^ num2<0)
print("assignment operator")
x=5
x+=num2
x-=num2
x*=num1
x//=num2
# Bitwise operations
print("\nBitwise Operations:")
print("num1 & num2:", num1 & num2)
print("num1 | num2:",num1 | num2)
print("num1 ^ num2:", num1 ^ num2)
print("~num1:", ~num1)
print("num1 << 1:", num1<< 1)
print("num1 >> 1:", num1 >> 1)
