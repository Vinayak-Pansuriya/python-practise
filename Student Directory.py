students = {
    "ravi":85,
    "meera":87,
    "maan":97,
    "rudra":99,
    "vinayak":120
}
while True:
    try:
        x = input("name: ").strip().lower()
        if x in students:
            print("students[x]")
        else:
            print("Not found")
    except EOFError:
        break
