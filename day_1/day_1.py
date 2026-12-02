def main():
    id_count_pairs = {}
    max_pairs = [(-1, -1), (-1, -1), (-1, -1)]
    min_pairs = [(999, 999), (999, 999), (999, 999)]
    
    with open("day_1/input.txt") as input_file:

        
        curr_id = input_file.readline().strip()

        while len(curr_id) != 0:
            curr_id = int(curr_id)
            if curr_id not in id_count_pairs.keys():
                id_count_pairs[curr_id] = 1

            else:
                curr_count = id_count_pairs[curr_id] + 1
                id_count_pairs[curr_id] = curr_count

                if curr_count > max_pairs[0][1]:
                    max_pairs[0] = (curr_id, curr_count)
                    max_pairs.sort()
                elif curr_count > max_pairs[1][1]:
                    max_pairs[1] = (curr_id, curr_count)
                    max_pairs.sort()
                elif curr_count > max_pairs[2][1]:
                    max_pairs[2] = (curr_id, curr_count)
                    max_pairs.sort()

            curr_id = input_file.readline().strip()

    print(f"Part One Answer: {max_pairs[0][0] * max_pairs[1][0] * max_pairs[2][0]}")

    for id_count in id_count_pairs.items():
        if id_count[1] < min_pairs[0][1]:
            min_pairs[0] = id_count
            min_pairs.sort(reverse=True)
        elif id_count[1] < min_pairs[1][1]:
            min_pairs[1] = id_count
            min_pairs.sort(reverse=True)
        elif id_count[1] < min_pairs[2][1]:
            min_pairs[2] = id_count
            min_pairs.sort(reverse=True)

    print(f"Part Two Answer: {min_pairs[0][0] * min_pairs[1][0] * min_pairs[2][0]}")

if __name__ == "__main__":
    main()