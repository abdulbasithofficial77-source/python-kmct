numbers = list(map(int, input("Enter numbers: ").split()))

result = ["over" if x > 100 else x for x in numbers]

print(result)

