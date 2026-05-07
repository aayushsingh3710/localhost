a=4
b=5
c=a+b
print("sum of a+b is",c)

# Prime No check
a=int(input("Enter a No: "))
b=0
for i in range(1,a+1):
    if a%i==0:
        b=b+1
if b==2:
    print("it is a prime no")
else:
    print("it is not a prime no")