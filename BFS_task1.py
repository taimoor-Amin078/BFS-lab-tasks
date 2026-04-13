# Graph dictionary based on Figure: Graph for BFS Implementation [cite: 18-27]
graph = {
    '5' : ['3','7'],
    '3' : ['2', '4'],
    '7' : ['8'],
    '2' : [],
    '4' : ['8'],
    '8' : []
}

visited = [] # List for visited nodes [cite: 29]
queue = [] # Initialize a queue [cite: 30]

def bfs(visited, graph, node): # Function for BFS [cite: 31]
    visited.append(node)
    queue.append(node)
    
    while queue: # Loop to visit each node [cite: 34-37]
        m = queue.pop(0) 
        print(m, end=" ") 
        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

print("Following is the Breadth-First Search:")
bfs(visited, graph, '5') # Starting from node 5 [cite: 42]

# activity 2
# Function to print the parent of each node using DFS [cite: 60-70]
def printParents(node, adj, parent):
    if (parent == 0):
        print(node, "-> Root")
    else:
        print(node, "->", parent)
    for cur in adj[node]:
        if (cur != parent):
            printParents(cur, adj, node)

# Function to print children of each node using BFS [cite: 72-89]
def printChildren(Root, adj):
    q = [Root]
    vis = [0] * len(adj)
    while q:
        node = q.pop(0)
        vis[node] = 1
        print(node, "-> ", end=" ")
        for cur in adj[node]:
            if vis[cur] == 0:
                print(cur, " ", end=" ")
                q.append(cur)
        print()

# Function to print leaf nodes [cite: 91-99]
def printLeafNodes(Root, adj):
    for i in range(1, len(adj)):
        if len(adj[i]) == 1 and i != Root:
            print(i, end=" ")
    print()

# Driver code to create the tree [cite: 111-131]
N = 7
Root = 1
adj = [[] for _ in range(N + 1)]
edges = [(1,2), (1,3), (1,4), (2,5), (2,6), (4,7)]
for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)

print("Parents:")
printParents(Root, adj, 0)
print("\nChildren:")
printChildren(Root, adj)
print("\nLeaf Nodes:")
printLeafNodes(Root, adj)

# task 1
class Node:
    def __init__(self, state, actions):
        self.state = state
        self.actions = actions # List of tuples (neighbor, weight) [cite: 170]

# Weighted graph based on Figure: Weighted Graph for Activity Lab Task 1 [cite: 171-217]
graph = {
    'A': Node('A', [('B', 6), ('C', 9), ('E', 1)]),
    'B': Node('B', [('A', 6), ('D', 3), ('E', 4)]),
    'C': Node('C', [('A', 9), ('F', 2), ('G', 3)]),
    'D': Node('D', [('B', 3), ('E', 5), ('F', 7)]),
    'E': Node('E', [('A', 1), ('B', 4), ('D', 5), ('F', 6)]),
    'F': Node('F', [('C', 2), ('E', 6), ('D', 7)]),
    'G': Node('G', [('C', 3)])
}

def bfs_path_cost(graph, start, goal):
    queue = [(start, [start], 0)] # (node, path, total_cost)
    visited = set()
    
    while queue:
        (node, path, cost) = queue.pop(0)
        if node == goal:
            return path, cost
        if node not in visited:
            visited.add(node)
            for (neighbor, weight) in graph[node].actions:
                queue.append((neighbor, path + [neighbor], cost + weight))

path, cost = bfs_path_cost(graph, 'A', 'G')
print(f"Goal Reached! Path: {path}, Total Cost: {cost}") [cite: 218]

#  task 2
# Map of Romania based on the provided figure [cite: 223-263]
romania_map = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Craiova': [('Drobeta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101)]
}

# Running BFS for Arad to Bucharest [cite: 268-270]
path, distance = bfs_path_cost(romania_map, 'Arad', 'Bucharest') # Using the same BFS logic
print(f"Path: {' -> '.join(path)}")
print(f"Total Distance: {distance}")