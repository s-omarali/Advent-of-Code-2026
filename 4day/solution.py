# read barcodes, each barcode is an ordered list
PATH = "input.txt"

def read_file_lines(path):
    with open(path, "r", encoding='utf-8') as file:
        # each line is a row
        lines = []
        for line in file:
            lines.append(line.strip())
    return lines

barcodes = read_file_lines(PATH)
