import random
import matplotlib.pyplot as plt

# Define tile codes for readability
EMPTY = 0
WALL = 1
ROOM = 2
HALLWAY = 3
TREASURE = 4
ENEMY = 5

# Generate a hybrid map: rooms + hallways + border walls
def generate_hybrid_map(width=100, height=100, room_count=10, room_min_size=5, room_max_size=10):
    # Initialize map with walls
    game_map = [[WALL for _ in range(width)] for _ in range(height)]

    rooms = []

    for _ in range(room_count):
        w = random.randint(room_min_size, room_max_size)
        h = random.randint(room_min_size, room_max_size)
        x = random.randint(1, width - w - 1)
        y = random.randint(1, height - h - 1)

        # Create a room
        for i in range(y, y + h):
            for j in range(x, x + w):
                game_map[i][j] = ROOM

        if rooms:
            # Connect to previous room with hallway
            prev_x, prev_y = rooms[-1]
            curr_x, curr_y = x + w // 2, y + h // 2
            if random.random() > 0.5:
                for i in range(min(prev_x, curr_x), max(prev_x, curr_x) + 1):
                    game_map[prev_y][i] = HALLWAY
                for i in range(min(prev_y, curr_y), max(prev_y, curr_y) + 1):
                    game_map[i][curr_x] = HALLWAY
            else:
                for i in range(min(prev_y, curr_y), max(prev_y, curr_y) + 1):
                    game_map[i][prev_x] = HALLWAY
                for i in range(min(prev_x, curr_x), max(prev_x, curr_x) + 1):
                    game_map[curr_y][i] = HALLWAY

        rooms.append((x + w // 2, y + h // 2))

    # Randomly sprinkle treasures and enemies
    for _ in range(100):
        x, y = random.randint(1, width - 2), random.randint(1, height - 2)
        if game_map[y][x] == ROOM:
            game_map[y][x] = random.choice([TREASURE, ENEMY])

    return game_map

# Generate and visualize the map
hybrid_map = generate_hybrid_map()

# Visualize using matplotlib
plt.figure(figsize=(10, 10))
plt.imshow(hybrid_map, cmap='tab20c', origin='upper')
plt.title("Hybrid Game Map")
plt.axis('off')
plt.show()