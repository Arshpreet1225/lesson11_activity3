x=int(input("enter a number:"))
sum=0
temp=x
while temp>0:
    digit=temp%10
    sum=sum+(digit**3)
    temp=temp//10
if x==sum:
    print(x,"is a amstrong number")
else:
    print(x,"is not a amstrong number")