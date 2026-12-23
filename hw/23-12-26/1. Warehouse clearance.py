def clearwarehouse(n):
    if n <= 0:
        return 0
    return 1 + clearwarehouse(n // 2)

n = 19
print(clearwarehouse(n))
