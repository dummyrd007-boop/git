def longest_empty(seats, c=0):
    if not seats:
        return c
    if seats[0] == 0:
        return longest_empty(seats[1:], c + 1)
    return max(c, longest_empty(seats[1:], 0))

seats = [0, 0, 1, 0, 0, 0, 1, 0]
print(longest_empty(seats))
