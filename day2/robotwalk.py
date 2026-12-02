robot_program = open("input_1.txt").readlines()[0]
pattern = ["r", "o", "y", "g", "b", "v"]
index_watcher = 0
counter = 0

while len(robot_program) > 1:
    if index_watcher == 5:
        index_watcher = 0
    else:
        index_watcher += 1

    if robot_program[0] == pattern[index_watcher]:
        counter += 1
        robot_program = robot_program[1::]
    else:
        counter += 1


print(counter)
