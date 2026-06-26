def bonus_calc(amount,rate,minus=1500):
    return minus+amount*rate
a1,r1,m1=map(int,input().split())
print(bonus_calc(a1,r1,m1))
a2,r2,m2=map(int,input().split())
print(bonus_calc(a2,r2,m2))