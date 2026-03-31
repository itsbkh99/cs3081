# ============================================================
# CS3081 - Artificial Intelligence
# Lab 2 - Part 1: Search
# Name: _______________________
# Student ID: _________________
# ============================================================

# Updated city map
city_map = {
    "Makkah":   ["Jeddah", "Taif"],
    "Jeddah":   ["Makkah", "Riyadh", "Madinah"],
    "Taif":     ["Makkah", "Riyadh", "Abha"],   # updated
    "Riyadh":   ["Jeddah", "Taif", "Dammam"],
    "Madinah":  ["Jeddah"],
    "Dammam":   ["Riyadh"],
    "Abha":     ["Taif"]                        # new city
}

# ============================================================
# STEP 1: Node
# ============================================================

class Node:
    def __init__(self, city, parent=None):
        self.city = city
        self.parent = parent

    def path(self):
        route = []
        current = self
        while current is not None:
            route.append(current.city)
            current = current.parent
        route.reverse()
        return route


# ============================================================
# STEP 2: BFS
# ============================================================

from collections import deque

def bfs(start, goal):
    print(f"\n🔍 Searching from '{start}' to '{goal}' using BFS...\n")

    start_node = Node(city=start)

    frontier = deque()
    frontier.append(start_node)

    explored = set()
    step = 1

    while frontier:
        current_node = frontier.popleft()
        current_city = current_node.city

        print(f"  Step {step}: Visiting '{current_city}'")
        step += 1

        if current_city == goal:
            print(f"\n✅ Goal reached! '{goal}' found.")
            return current_node.path()

        explored.add(current_city)

        for neighbor in city_map[current_city]:
            if neighbor not in explored:
                neighbor_node = Node(city=neighbor, parent=current_node)
                frontier.append(neighbor_node)
                explored.add(neighbor)

    print("❌ No path found.")
    return None


# ============================================================
# STEP 3: Run
# ============================================================

if __name__ == "__main__":

    start_city = "Makkah"
    goal_city  = "Abha"   

    result = bfs(start_city, goal_city)

    if result:
        print(f"\n📍 Path found ({len(result)-1} steps):")
        print(" → ".join(result))
    else:
        print("\nNo path exists between the two cities.")