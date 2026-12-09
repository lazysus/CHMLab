from collections import Counter

import matplotlib.pyplot as plt

from func import count_iter


def neighbors(a, b, c):
    for step in (-1, 1):
        yield f"a{step:+}", ((a + step) % b, b, c)
        yield f"c{step:+}", (a, b, (c + step) % b)
        new_b = b + step
        if new_b >= 2:
            yield f"b{step:+}", (a % new_b, new_b, c % new_b)


def sensitivity(point, new_point, n, new_n):
    input_change = 0
    for old, new in zip(point, new_point):
        part = abs(new - old) / max(abs(old), 1)
        input_change = max(input_change, part)
    if input_change == 0:
        return 0
    output_change = abs(new_n - n) / max(n, 1)
    return output_change / input_change


def condition(point, model):
    n = model(*point)
    best = (n, 0, "-", point, n)
    for name, new_point in neighbors(*point):
        new_n = model(*new_point)
        s = sensitivity(point, new_point, n, new_n)
        if s > best[1]:
            best = (n, s, name, new_point, new_n)
    return best


def main():
    print("1. Примеры скачков")
    print("      (a, b, c)    Шаг          Сосед    N до   N после")
    shown = Counter()

    with open("changes_table.txt", "w", encoding="utf-8") as file:
        print("a b c N | a-1 a+1 b-1 b+1 c-1 c+1", file=file)
        for b in (7, 11, 13, 17):
            for a in (2, 3, 5):
                for c in range(b):
                    point = (a, b, c)
                    n = count_iter(*point)
                    row = {}
                    for name, new_point in neighbors(*point):
                        new_n = count_iter(*new_point)
                        row[name] = new_n
                        key = name[0]
                        if n != new_n and shown[key] < 3 and name != "c-1":
                            print(f"{str(point):>15} {name:>6} {str(new_point):>14} {n:7} {new_n:9}")
                            shown[key] += 1
                    print(a, b, c, n, "|", row["a-1"], row["a+1"],
                          row["b-1"], row["b+1"], row["c-1"], row["c+1"], file=file)

    print("\n2. Обусловленность десяти точек")
    points = [(2, 7, 4), (2, 7, 3), (3, 11, 1), (0, 7, 0), (0, 7, 1),
              (1, 7, 1), (2, 11, 0), (5, 13, 1), (3, 17, 2), (2, 50, 1)]
    for point in points:
        n, k, name, new_point, new_n = condition(point, count_iter)
        print(f"{str(point):>15}  N={n:<3}  k={k:8.4f}  {name:>3}  N после={new_n}")

    print("\n3. Переходы от нуля к ненулевому ответу")
    examples = [((2, 7, 0), (2, 7, 1)), ((2, 7, 3), (2, 7, 4)),
                ((10, 49, 0), (10, 50, 0))]
    for point, new_point in examples:
        n = count_iter(*point)
        new_n = count_iter(*new_point)
        s = sensitivity(point, new_point, n, new_n)
        print(f"{point} -> {new_point}: N = {n} -> {new_n}, S = {s:.4f}")

    freq, shares = Counter(), []
    best, stable = (-1, None, None), None
    for b in range(2, 51):
        changed = 0
        for a in range(b):
            for c in range(b):
                point = (a, b, c)
                n, k, name, new_point, new_n = condition(point, count_iter)
                freq[n] += 1
                if k > 0:
                    changed += 1
                elif b >= 3 and stable is None:
                    stable = point
                if k > best[0]:
                    best = (k, point, new_point)
        shares.append(changed / (b * b))

    print("\n4. Итоги при b <= 50")
    total = sum(freq.values())
    print("Всего:", total, "| N = 0:", freq[0], "| N >= 2:", total - freq[0] - freq[1])
    print("Максимум (k, точка, сосед):", best)
    print("Устойчивая точка:", stable)

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].bar(list(freq), list(freq.values()))
    ax[0].set(xlabel="Число решений N", ylabel="Число точек", yscale="log")
    ax[1].plot(range(2, 51), shares, ".-")
    ax[1].set(xlabel="Модуль b", ylabel="Доля точек, где N меняется")
    fig.tight_layout()
    fig.savefig("sensitivity_plots.png", dpi=180)


if __name__ == "__main__":
    main()