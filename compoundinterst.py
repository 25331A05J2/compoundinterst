# compoundinterst
p=float(input("enter principal amount"))
t=float(input("enter time:"))
r=float(input("enter rate of interst:"))
amount=p*(1+r/100)**t
ci = amount-p
print("compound interst :",ci)
