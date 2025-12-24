# StrongeNumber

def strongeNumber(n):
    out=0
    a=n
    while n>0:
        rem=n%10
        fact=1
        while rem>0:
            fact=fact*rem
            rem=rem-1
        out=out+fact
        n=n//10
    if a==out:
        return "StrongeNumber"
    else:
        return "Not a StrongeNumber"

n=int(input("Enter the Number : "))
print(strongeNumber(n))