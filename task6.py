def prem(*gigs):
    yay='j'
    gayay=[]
    for g in gigs:
        if g<10000:
            yay=0
        if 10000<g<50000:
            yay=g*0.05
        if 50000<g:
            yay=g*0.1
        gayay.append(yay)
    return sum(gayay)
print(prem(5000, 12000, 60000, 8000))
