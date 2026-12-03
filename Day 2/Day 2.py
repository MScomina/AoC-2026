from pathlib import Path
from time import perf_counter as time

def main():
    
    data : list[str] = []

    output_1, output_2 = (0, 0)

    p = Path(__file__).with_name("input.txt")

    with p.open("r") as f:
        data = f.read().splitlines()

    start_time_1 = time()

    # Part 1 sounds very similar to a modulo calculation. 
    # One can easily solve it by counting the number of times the light (which corresponds to a number)
    # goes down, which requires a full "modulo loop".

    CONVERTER : dict[str, int] = {
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5,
        "r" : 6,
    }

    color_numbers : list[int] = []

    for char in data[0]:
        color_numbers.append(CONVERTER[char])

    previous_color = CONVERTER["r"]

    for color_number in color_numbers:
        output_1 += ((color_number - previous_color - 1) % len(CONVERTER)) + 1    # Modulo ranging from 1 to 6.
        previous_color = color_number

    print("Total time Task 1 (ms):", (time()-start_time_1)*1000)
    print(output_1)
    start_time_2 = time()

    # Part 2 just requires to sort the numbers to maximize movement. Ideally,
    # best sorting key would be rvbgyo (6, then 5 etc).
    # One easily realizes that the value each color adds is 6*amount, and switching between neighbor
    # colors is -1. The answer is, then, just 6*length - (6-min_color).
    # One has to then check for the "smallest color".

    smallest_color = min(color_numbers)

    output_2 = len(CONVERTER)*len(data[0]) - (len(CONVERTER)-smallest_color)

    print("Total time Task 2 (ms):", (time()-start_time_2)*1000)
    print(output_2)

if __name__ == "__main__":
    main()