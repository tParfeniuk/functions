def anton(revenue,costs):
    if revenue < costs:
        return 0
    return (revenue-costs)*(1-0.18)
res1=anton(35000, 15000)
res2=anton(35000, 45000)
print(res1)
print(res2)

