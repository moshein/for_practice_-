grid = []

for i in range(7):
    for j in range(7):
        if j<= i:
            grid[i][j].append('*')
            

print(grid)