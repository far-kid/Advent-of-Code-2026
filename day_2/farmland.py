from pathlib import Path
file = (Path(__file__).parent / "input" / "input.txt").read_text()

input_sequence = str(file)
print(input_sequence)

colors = "roygbv"
lookup = {}

for current in colors:
    for target in colors:
            distance = (colors.index(target)- colors.index(current))%6
            if distance == 0:
                distance = 6
            
            lookup[current , target] = distance

total_traveled = 0
current_color = 'r'
for i in input_sequence:
    distance = lookup[current_color , i]
    
    total_traveled+=distance
    current_color = i

print(total_traveled)


