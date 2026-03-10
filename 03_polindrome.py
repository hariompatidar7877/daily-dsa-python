n = int(input("Give me your number"))
num = n
result = 0
while num>0:
    last_number=num%10
    result=(result*10)+last_number
    num=num//10

print(result==n)