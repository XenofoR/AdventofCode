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

last = [0,6]
second_last = [0,6]
third_last = [0,6]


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

for d in dict:
    if dict[d] < last[1]:
        third_last = second_last
        second_last = last
        last = [d, dict[d]]
    elif dict[d] < second_last[1]:
        third_last = second_last
        second_last = [d, dict[d]]
    elif dict[d] < third_last[1]:
        third_last = [d, dict[d]]

print(first, second, third)
print(last, second_last, third_last)


print(int(first[0]) * int(second[0]) * int(third[0]))
print(int(last[0]) * int(second_last[0]) * int(third_last[0]))



