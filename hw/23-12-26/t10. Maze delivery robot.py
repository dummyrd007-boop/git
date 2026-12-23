def count_paths(grid, r=0, c=0):
    rows = len(grid)
    cols = len(grid[0])
    
    if r >= rows or c >= cols or grid[r][c] == 1:
        return 0
    if r == rows - 1 and c == cols - 1:
        return 1
    
    right = count_paths(grid, r, c + 1)
    down = count_paths(grid, r + 1, c)
    
    return right + down

grid = [[0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]]
print(count_paths(grid))
