file = open("input/day3.txt")

input = file.read()

file.close()

lines = input.splitlines()

matrix = map(lambda x: list(x), lines)

test_matrix = [
    ["#", ".", "#", ".", "#"],
    [".", ".", ".", ".", "."],
    ["#", ".", "#", ".", "#"],
    [".", ".", ".", ".", "."],
    ["#", ".", "#", ".", "#"]
]

def convert_tree_to_int(position, index):
    if position == "#":
        return index
    else:
        return position

def aggregate_positions(row):
    aggregated = []
    while row:
        current_pos = row.pop(0)
        for remaining in row:
            aggregated.append((current_pos, remaining))
    return aggregated

position_matrix = list(map(lambda row: [convert_tree_to_int(pos, idx) for idx, pos in enumerate(row)], matrix))

position_matrix = list(map(lambda ls: [ x for x in ls if type(x) == int ], position_matrix))

position_matrix = list(map(aggregate_positions, position_matrix))

##print(list(position_matrix[0]))

for row in position_matrix:
    print(row)

squares = 0
while position_matrix:
    current_row = position_matrix.pop(0)
    for coordinate in current_row:
        y_distance = coordinate[1] - coordinate[0] - 1
        if position_matrix.__len__() > y_distance and coordinate in position_matrix[y_distance]:
            squares += 1

print(squares)
