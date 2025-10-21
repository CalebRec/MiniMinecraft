# Mini Minecraft clone (text-based)
world_size = 44
world = [[" " for _ in range(world_size)] for _ in range(world_size)]

def print_world():
    for row in world:
        print("|" + "|".join(row) + "|")
    print()

def place_block(x, y):
    if 0 <= x < world_size and 0 <= y < world_size:
        world[y][x] = "#"

def remove_block(x, y):
    if 0 <= x < world_size and 0 <= y < world_size:
        world[y][x] = " "

# Game loop
print("Mini Minecraft! Commands: place x y, remove x y, show, quit")
while True:
    cmd = input("> ").split()
    if not cmd:
        continue
    if cmd[0] == "quit":
        break
    elif cmd[0] == "show":
        print_world()
    elif cmd[0] == "place" and len(cmd) == 3:
        place_block(int(cmd[1]), int(cmd[2]))
    elif cmd[0] == "remove" and len(cmd) == 3:
        remove_block(int(cmd[1]), int(cmd[2]))
    else:
        print("Unknown command")
