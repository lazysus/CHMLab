from statistics import median
from time import perf_counter
from func import count_naive, count_fastpow, count_iter
import matplotlib.pyplot as plt

a = 2
c = 1
b_values = [100, 300, 1000, 3000, 10000]
methods = [count_naive, count_fastpow, count_iter]

plt.figure(figsize=(9,5))

for method in methods:
    results = []
    print(method.__name__, flush=True)

    for b in b_values:
        times = []

        for i in range(3):
            start = perf_counter()
            method(a, b, c)
            end = perf_counter()
            times.append(end - start)

        time_sec = median(times)
        results.append(time_sec)
        print(f"b= {b}: {time_sec:.8f} c", flush=True)

    plt.loglog(b_values, results, marker='o', label=method.__name__)

plt.xlabel('b')
plt.ylabel('c')
plt.title("Время работы методов при a = 2, c = 1")
plt.grid(True, which='both', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("time_plot.png", dpi=200)
plt.show()