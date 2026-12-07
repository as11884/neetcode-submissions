from collections import deque
class Graph:
    
    def __init__(self):
        self.adjlist = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjlist:
            self.adjlist[src] = []
        if dst not in self.adjlist:
            self.adjlist[dst] = []
        self.adjlist[src].append(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adjlist:
            return False
        
        neighbor = self.adjlist[src]
        if dst not in neighbor:
            return False
        
        else:
            neighbor.remove(dst)
            return True

    def hasPath(self, src: int, dst: int) -> bool:
        
        queue = deque()
        visited = set()

        queue.append(src)
        visited.add(src)

        while queue:
            p = queue.popleft()

            if p == dst:
                return True
            
            for neighbor in self.adjlist[p]:
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)

        return False