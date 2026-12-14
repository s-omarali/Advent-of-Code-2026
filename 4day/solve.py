PATH = "input.txt"
def read_file(input):
    with open("input.txt") as file:
        barcodes = file.read().splitlines()

    return barcodes

def get_possible_sequences(barcode):
    possible_sequences = []
    for i in range(len(barcode)):
        if i == 0:
            continue
        possible_sequences.append(barcode[:i+1])

    return possible_sequences

def get_fewest_sequences(bcode_list):
    shortest_sequences = []
    for barcode in barcodes:
        possible_sequences = get_possible_sequences(barcode)
        for sequence in possible_sequences:            
            if sequence == barcode[len(sequence): len(sequence * 2) + 1]: # the next sequence of identical length
                shortest_sequences.append(len(sequence))
            elif '?' in sequence:
                ss

            continue

    return sum(shortest_sequences)


if __name__ == "__main__":
    barcodes = read_file(PATH)
    print(get_fewest_sequences(barcodes))