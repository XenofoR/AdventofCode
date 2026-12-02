file = open("input/day1.txt")

input = file.read()

file.close()

list = input.splitlines()

dict = dict()

while list:
    current = list.pop()
    if current in dict:
        dict[current] += 1
    else:
        dict[current] = 1

first = [0,0]
second = [0,0]
third = [0,0]



for d in dict:
    if dict[d] > first[1]:
        third = second
        second = first
        first = [d, dict[d]]
    elif dict[d] > second[1]:
        third = second
        second = [d, dict[d]]
    elif dict[d] > third[1]:
        third = [d, dict[d]]

print(first, second, third)

print(int(first[0]) * int(second[0]) * int(third[0]))



