#Convert 12-hour time to 24-hour format. Ask again if the input is invalid. Check that 12:00 AM gives 00:00.<br>
#Input: 9:30 PM → Output: 21:30

def convert_time(s):
    time, sep, period = s.rpartition(" ")
    x, sep, y = time.rpartition(":")
    x = int(x)
    y = int(y)

    if not (1 <= x <= 12 and 0 <= y <= 59) or period not in ["am", "pm"]:
        raise ValueError

    if x == 12:
        x = 0
    if period == "pm":
        x += 12

    print(f"{x:02}:{y:02}")


def main():
    while True:
        try:
            convert_time(input("Time: ").strip().lower())
            break
        except ValueError:
            pass

main()