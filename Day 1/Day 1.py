from pathlib import Path
from time import perf_counter as time

from operator import itemgetter

def main():
    
    data : list[str] = []

    output_1, output_2 = (0, 0)

    p = Path(__file__).with_name("input.txt")

    with p.open("r") as f:
        data = f.read().splitlines()

    start_time_1 = time()

    # Part 1 is easily solvable by just using the rows as hash keys and counting.

    total_count : dict[str, int] = {}

    for entry in data:
        if entry not in total_count:
            total_count[entry] = 1
        else:
            total_count[entry] += 1

    biggest = dict(sorted(total_count.items(), key=itemgetter(1), reverse=True)[:3])
    output_1 = 1

    for key in biggest:
        output_1 *= int(key)

    print("Total time Task 1 (ms):", (time()-start_time_1)*1000)
    print(output_1)
    start_time_2 = time()

    # Part 2 is the same, except you pick the smallest values.

    smallest = dict(sorted(total_count.items(), key=itemgetter(1))[:3])
    output_2 = 1

    for key in smallest:
        output_2 *= int(key)

    print("Total time Task 2 (ms):", (time()-start_time_2)*1000)
    print(output_2)

if __name__ == "__main__":
    main()