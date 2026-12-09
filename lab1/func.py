def count_naive(a: int, b: int, c: int) -> int:
    count_ans = 0

    for y in range(b):
        ost = 1

        for i  in range(y):
            ost = (ost * a) % b

        if ost == c:
            count_ans = count_ans + 1
    return count_ans

def count_fastpow(a: int, b: int, c: int) -> int:
    count_ans = 0

    for y in range(b):
        ost = pow(a, y, b)

        if ost == c:
            count_ans = count_ans + 1
    return count_ans

def count_iter(a: int, b: int, c: int) -> int:
    count_ans = 0
    ost = 1

    for y in range(b):
        if ost == c:
            count_ans = count_ans + 1

        if y < b - 1:
            ost = (ost * a) % b
    return count_ans

for a,b,c in [(2, 7, 4), (2, 7, 3), (3, 11, 1), (0, 7, 0), (0, 7, 1)]:
    print(a, b, c, count_naive(a,b,c), count_fastpow(a,b,c), count_iter(a,b,c))