waypoints = ["r","o", "y", "g", "b", "v"]

test_program = ["v", "r","v", "b", "v", "g"]

file = open("input/day2.txt")
input = file.read()
file.close()

program = list(input)

current_waypoint = 0

def count_waypoint(next_sequence):
    count = 0
    global current_waypoint
    while waypoints[current_waypoint] != next_sequence:
        current_waypoint += 1
        count += 1
        if current_waypoint >= len(waypoints):
            current_waypoint = 0
    if count == 0: 
        count = 6
    return count



steps = map(count_waypoint, program)

##print(list(steps))

##print(sum(list(steps)))

def increment_waypoint(waypoint):
    if waypoint == 0:
        return 5
    else:
        return waypoint - 1

new_program = []
desired_waypoint = 0
while program:
    if waypoints[desired_waypoint] in program:
        waypoint_index = program.index(waypoints[desired_waypoint])
        new_program.append(program.pop(waypoint_index))
    else:
        desired_waypoint = increment_waypoint(desired_waypoint)

current_waypoint = 0
steps_2 = map(count_waypoint, new_program)


##print(list(steps_2))
##print(sum(list(steps_2)))