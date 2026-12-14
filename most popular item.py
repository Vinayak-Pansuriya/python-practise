names = {}
while True:
    try:
        x = input("input: ").strip().lower()
        if x in names:
            names[x] += 1
        else:
            names[x] = 1
    except EOFError:
        break
highest = names.get[0]

for name in (1, names):
    if names.get(name) > names.get[name-1]:
        best = names[name]
        highest = names[name]
    elif names.get[name] < names.get[name-1]:
        highest = names[name-1]
        best = names[name-1]

print(best, highest)

