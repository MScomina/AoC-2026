from pathlib import Path
from time import perf_counter as time

def main():
    
    data : list[str] = []

    output_1, output_2 = (0, 0)

    p = Path(__file__).with_name("input.txt")

    with p.open("r") as f:
        data = f.read().splitlines()

    start_time_1 = time()

    #   Part 1 goes here

    print("Total time Task 1 (ms):", (time()-start_time_1)*1000)
    print(output_1)
    start_time_2 = time()

    #   Part 2 goes here

    print("Total time Task 2 (ms):", (time()-start_time_2)*1000)
    print(output_2)

if __name__ == "__main__":
    main()