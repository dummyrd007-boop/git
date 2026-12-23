def find_cost(route):
    if len(route) == 1:
        return 0
    
    distance = abs(route[1] - route[0])
    step_cost = distance * 2
    
    return step_cost + find_cost(route[1:])

checkpoints = [5, 2, 8]
full_route = [0] + checkpoints + [0]
print(find_cost(full_route))
