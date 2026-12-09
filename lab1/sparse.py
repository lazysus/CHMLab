from time import perf_counter

from changes import condition


def make_y(b: int) -> set[int]:
    values = set()
    for i in range(500):
        values.add(i * (b - 1) // 499)
    return values


def count_sp_naive(a: int, b: int, c: int) -> int:
    count_ans = 0
    for y in make_y(b):
        ost = 1
        for _ in range(y):
            ost = ost * a % b
        if ost == c:
            count_ans += 1
    return count_ans


def count_sp_fastpow(a: int, b: int, c: int) -> int:
    count_ans = 0
    for y in make_y(b):
        ost = pow(a, y, b)
        if ost == c:
            count_ans += 1
    return count_ans


def count_sp_iter(a: int, b: int, c: int) -> int:
    values = make_y(b)
    count_ans = 0
    ost = 1
    for y in range(b):
        if y in values and ost == c:
            count_ans += 1
        if y < b - 1:
            ost = ost * a % b
    return count_ans


print("1. Проверка разреженной модели")
tests = [(2, 1000, 1), (5, 5000, 2), (3, 100000, 1)]

for a, b, c in tests:
    n1 = count_sp_naive(a, b, c)
    n2 = count_sp_fastpow(a, b, c)
    n3 = count_sp_iter(a, b, c)
    assert n1 == n2 == n3
    print(f"({a}, {b}, {c}) — общий ответ трёх методов: {n1}", flush=True)

print("\n2. Время работы при a = 2, c = 1, k = 500")
print("Время в секундах. Знак ~ обозначает прогноз.")
print(f"{'Модуль b':<10} {'Наивный':>14} {'Быстрая степень':>18} {'Итеративный':>15}", flush=True)

methods = (count_sp_naive, count_sp_fastpow, count_sp_iter)
rates = {}

for power in (3, 5, 7, 9, 12, 15):
    b = 10 ** power
    row = []

    for method in methods:
        ops = b - 1
        if method == count_sp_naive:
            ops = sum(make_y(b))

        slow = method != count_sp_fastpow
        estimate = rates.get(method, 0) * ops
        if slow and (estimate > 60 or b >= 10**9):
            row.append(f"~{estimate:.4g}")
            continue

        start = perf_counter()
        method(2, b, 1)
        seconds = perf_counter() - start
        row.append(f"{seconds:.8f}")

        if slow:
            rates[method] = seconds / ops

    label = f"10^{power}"
    print(f"{label:<10} {row[0]:>14} {row[1]:>18} {row[2]:>15}", flush=True)

print("\n3. Обусловленность при a = 2, c = 1")
for power in (6, 9, 12):
    b = 10 ** power
    n, k, name, new_point, new_n = condition((2, b, 1), count_sp_fastpow)
    print(f"b = 10^{power}: κ = {k:.6g}")
    print(f"  При изменении {name} число решений: {n} → {new_n}")

print("\n4. Примеры при b = 10^12, c = 1")
b = 10**12
for a in (0, 1, 2, b - 1):
    n = count_sp_fastpow(a, b, 1)
    print(f"  При a = {a}: N = {n}")