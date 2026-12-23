def count_routes(n, broken, step=0):
    if step > n or step in broken:
        return 0
    if step == n:
        return 1
    
    one_step = count_routes(n, broken, step + 1)
    two_steps = count_routes(n, broken, step + 2)
    
    return one_step + two_steps

n = 5
broken = [3]
print(count_routes(n, broken))
