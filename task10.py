transfers = [50, 1500, 3200, 15, 25000, 400, 31000]
isok=list(filter(lambda x: 100<x<20000, transfers))
print(*isok)