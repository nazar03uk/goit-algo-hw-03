def hanoi(n, source, auxiliary, target, state):
    if n == 1:
        disk = state[source].pop()
        state[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {state}")
        return

    hanoi(n - 1, source, target, auxiliary, state)

    hanoi(1, source, auxiliary, target, state)

    hanoi(n - 1, auxiliary, source, target, state)


def main():
    n = int(input("Введіть кількість дисків: "))
    state = {"A": list(range(n, 0, -1)), "B": [], "C": []}

    print(f"Початковий стан: {state}")
    hanoi(n, "A", "B", "C", state)
    print(f"Кінцевий стан: {state}")


if __name__ == "__main__":
    main()
