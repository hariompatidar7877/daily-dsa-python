n= int(input("Enter your number"))
num = n
result = 0
a = len(str(num))
while num>0:
    last_number = num%10
    result=result+(last_number**a)
    num=num//10
print(result==n)