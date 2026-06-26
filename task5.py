def analyze_branches(goal,*gigs):
    cunter=0
    for g in gigs:
        if g>goal:
            cunter+=1
    return sum(gigs),cunter
print(analyze_branches(50000, 45000, 52000, 60000, 30000))
