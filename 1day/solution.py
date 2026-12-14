# puzzle part 1: get most common ids from input, multiply em together

def parse_input(input):
    numbers = [] 
    with open(input, "r", encoding = 'utf-8') as file:
        for line in file:
            number = int(line)
            numbers.append(number)
    return numbers

numbers = parse_input("input.txt")


def most_common(numbers):
    number_counts = {}
    for num in numbers:
        number_counts[num] = number_counts.get(num, 0) + 1 # look at the current count for num and set to 0 if empty, add 1 to count
    
    top3 = sorted(number_counts, key=number_counts.get, reverse=False)[:3] # reverse=True bc want highest to lowest, key = .get bc we want to sort by values not by the keys
    return top3
    
        
        

top3_counts = most_common(numbers)
sum = 1
for count in top3_counts:
    sum *= count
    
print(sum)


# PART TWO REVERSE = FALSE