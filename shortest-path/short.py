# Dijkstra’s algorithm solves for the shortest distance between two vertices on a graph developed in the 1950s.
# The general structure for the algorithm is as follows:
'''
1) Create a set sptSet (shortest path tree set) that keeps track of vertices included in shortest path tree, i.e., whose minimum distance from source is calculated and finalized. Initially, this set is empty. 
2) Assign a distance value to all vertices in the input graph. Initialize all distance values as INFINITE. 
Assign distance value as 0 for the source vertex so that it is picked first. 
3) While sptSet doesn't include all vertices: 
- Pick a vertex u which is not there in sptSet and has minimum distance value.
- Include u to sptSet.
- Update distance value of all adjacent vertices of u. To update the distance values, iterate through all adjacent vertices. For every adjacent vertex v, if the sum of a distance value of u (from source) and weight of edge u-v, is less than the distance value of v, then update the distance value of v.'''


# In this program you are tasked to write the algorithm to compute an example graph found in the text book (excerise 1-5)

# define the graph
class Graph:
    # constructor to define vertices
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [] #empty list that will hold adjacent matrix

    # helper method to find the vertex with the smallest distance value
    def min_distance(self, dist, spt_set):
        min_val = float('inf') # set to inf to ensure any value will replace
        min_index = -1 # no vertex has been selected yet
        
        # iterate through all vertices (v)
        for v in range(self.V):
            if dist[v] < min_val and not spt_set[v]:
                min_val = dist[v]
                min_index = v

        return min_index

    def dijkstra(self, src, dest):

        
        dist = [float('inf')] * self.V
        dist[src] = 0
        spt_set = [False] * self.V # boolean list
        

        # loop through all vertices, call the method
        for _ in range(self.V):
            u = self.min_distance(dist, spt_set)
            spt_set[u] = True

            for v in range(self.V):
                if (
                    self.graph[u][v] > 0
                    and not spt_set[v]
                    and dist[v] > dist[u] + self.graph[u][v]
                ):
                    dist[v] = dist[u] + self.graph[u][v]

        return dist[dest]

def main():
    print("Enter the file name:")
    nn = input()
    print("You entered: " + nn)

    print("The edges of the graph")
    g = Graph(11)
    g.graph = [
        [0, 3, 0, 0, 5, 0, 0, 4, 0, 0, 0],  # a
        [3, 0, 2, 0, 5, 7, 0, 0, 0, 0, 0],  # b
        [0, 2, 0, 3, 0, 2, 0, 0, 0, 0, 0],  # c
        [0, 0, 3, 0, 0, 0, 7, 0, 0, 0, 2],  # d
        [5, 5, 0, 0, 0, 4, 0, 7, 0, 0, 0],  # e
        [0, 7, 2, 0, 4, 0, 4, 0, 5, 3, 0],  # f
        [0, 0, 0, 7, 0, 4, 0, 0, 0, 4, 6],  # g
        [4, 0, 0, 0, 7, 0, 0, 0, 2, 0, 0],  # h
        [0, 0, 0, 0, 0, 5, 0, 2, 0, 6, 0],  # i
        [0, 0, 0, 0, 0, 3, 4, 0, 6, 0, 5],  # j
        [0, 0, 0, 2, 0, 0, 6, 0, 0, 5, 0],  # z
    ]

    print("Enter the source vertex (a-z):")
    src = input().strip()
    print("Enter the destination vertex (a-z):")
    dest = input().strip()

    vertex_map = {
        "a": 0,
        "b": 1,
        "c": 2,
        "d": 3,
        "e": 4,
        "f": 5,
        "g": 6,
        "h": 7,
        "i": 8,
        "j": 9,
        "z": 10,
    }
    # ensure all entered vertices are valid (exist in vertex_map)
    if src in vertex_map and dest in vertex_map:
        shortest_path = g.dijkstra(vertex_map[src], vertex_map[dest])
        print(f"The shortest path from {src} to {dest} is {shortest_path}")
    else:
        print("Invalid vertices entered.")

if __name__ == "__main__":
    main()
