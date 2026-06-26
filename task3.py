def conv_currency(amount,rate,fee=0):
    return amount*rate*(1-fee)
a,r,f=map(int,input().split())
gig=conv_currency(a,r,f)
print(gig)