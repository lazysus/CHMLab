b = 10000
k = 500

short_y = set()

for i in range(k):
    y = i * (b - 1) // (k - 1)
    short_y.add(y)

naive_full = 0
naive_short = 0
fastpow_full = 0
fastpow_short = 0

for y in range(b):
    naive_full = naive_full + y
    temp = y
    ops = 0

    while temp > 0:
        if temp % 2 == 1:
            ops = ops + 1

        temp = temp // 2

        if temp > 0:
            ops = ops + 1

    fastpow_full = fastpow_full + ops

    if y in short_y:
        naive_short = naive_short + y
        fastpow_short = fastpow_short + ops

iter_ops = b - 1

print("naive:", naive_full, naive_short)
print("fastpow:", fastpow_full, fastpow_short)
print("iter:", iter_ops, iter_ops)