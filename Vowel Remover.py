text = input("say: ")
result = ""
count = 0

for char in text:
    if char.lower() in "aeiou":
        count += 1
    else:
        result += char

print(result)
print(count)