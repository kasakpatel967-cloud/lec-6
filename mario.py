while True:
    height = int(input("Height: "))

    if height > 0:
        break

for i in range(1, height + 1):
    spaces = " " * (height - i)
    blocks = "#" * i

    print(spaces + blocks + "  " + blocks)
