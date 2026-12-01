f1 = open("input.txt")

id_s = f1.read().split()

finals = {}

for id in id_s:
    if id not in finals:
        finals[id] = 1
    else:
        finals[id] += 1

sorted = dict(sorted(finals.items(), key=lambda item: item[1], reverse=True))

val_list = []

for element in sorted:
    if len(val_list) < 3:
        val_list.append(int(element))
    else:
        break

prod = 1

for val in val_list:
    prod = prod * val

print(sorted)
print(val_list)
print(prod)
