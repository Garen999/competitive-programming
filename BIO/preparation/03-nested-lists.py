grid = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]

total = 0
maximum = grid[0][0]

row_totals = [0 for _ in range(len(grid))]
col_totals = [0 for _ in range(len(grid[0]))]

for i in range(len(grid)):
    for j in range(len(grid[i])):
        total += grid[i][j]

        if grid[i][j] > maximum:
            maximum = grid[i][j]

        row_totals[i] += grid[i][j]
        col_totals[j] += grid[i][j]

print(
    f"Sum: {total}", 
    f"\nMax: {maximum}", 
    f"\nRow Sums (top to bottom): {row_totals}", 
    f"\nColumn Sums (left to right): {col_totals}"
)

