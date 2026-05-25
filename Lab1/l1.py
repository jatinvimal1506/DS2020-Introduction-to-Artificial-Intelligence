# Filename: l1.py
class YantraCollector:
    """
    YantraCollector class to solve the yantra collection puzzle.
    The player must collect all yantras sequentially and reach the exit.
    """
    
    def __init__(self, grid):
        """
        Initializes the game with the provided grid.

        Args:
            grid (list of list of str): The grid representing the puzzle.
        """
        self.grid = grid
        self.n = len(grid)
        self.start = self.find_position('P')
        self.exit = None
        self.yantras = self.find_all_yantras()
        self.revealed_yantra = self.find_position('Y1')
        self.collected_yantras = 0
        self.total_frontier_nodes = 0
        self.total_explored_nodes = 0
        
    def find_position(self, symbol):
        """
        Finds the position of a given symbol in the grid.

        Args:
            symbol (str): The symbol to locate.

        Returns:
            tuple or None: The position of the symbol, or None if not found.
        """
        for i in range(self.n):
            for j in range(self.n):
                if self.grid[i][j] == symbol:
                    return (i, j)
        return None

    def find_all_yantras(self):
        """
        Finds and stores the positions of all yantras in the grid.

        Returns:
            dict: A dictionary mapping yantra numbers to their positions.
        """
        positions = {}
        for i in range(self.n):
            for j in range(self.n):
                if self.grid[i][j].startswith('Y'):
                    positions[int(self.grid[i][j][1:])] = (i, j)
                elif self.grid[i][j] == 'E':
                    self.exit = (i, j)
        return positions

    def reveal_next_yantra_or_exit(self):
        """
        Reveals the next yantra in sequence or the exit when all yantras are collected.
        """
        self.collected_yantras += 1
        if self.collected_yantras + 1 in self.yantras:
            self.revealed_yantra = self.yantras[self.collected_yantras + 1]
        elif self.collected_yantras == len(self.yantras):
            self.revealed_yantra = self.exit
        else:
            self.revealed_yantra = None

    def goal_test(self, position):
        """
        Checks if the given position matches the currently revealed yantra or exit.

        Args:
            position (tuple): The current position to check.
        """
        if position == self.revealed_yantra:
            return True
        else:
            return False
         
    def get_neighbors(self, position):
        """
        Generates valid neighboring positions for the given position.

        Args:
            position (tuple): The current position of the player.
        """

        neighbours = []

        n = len(self.grid) #Number of rows
        m = len(self.grid[0]) #Number of columns

        row,col = position

        # Order: UP, RIGHT, DOWN, LEFT
        rowdi = [-1,0,1,0]
        coldi = [0,1,0,-1]

        for i in range(4):
            new_row = row + rowdi[i]
            new_col = col + coldi[i]

            if 0<=new_row<n and 0<=new_col<m:
                if self.grid[new_row][new_col] != '#' and self.grid[new_row][new_col] != 'T':
                    neighbours.append((new_row,new_col))
        
        return neighbours

    def bfs(self, start, goal):
        """
        Performs Breadth-First Search (BFS) to find the path to the goal.

        Args:
            start (tuple): The starting position.
            goal (tuple): The goal position.
        """
        frontier = [start]  
        explored = []               
        parent = {start: None}  

        while frontier:
            current = frontier.pop(0)   
            explored.append(current)

            if current == goal:
                path = []
                node = current
                while node is not None:
                    path.append(node)
                    node = parent[node]
                path.reverse()

                return path, len(frontier), len(explored)

            for neighbour in self.get_neighbors(current):
                if neighbour not in explored and neighbour not in frontier:
                    parent[neighbour] = current
                    frontier.append(neighbour)

        return None, len(frontier), len(explored)      

    def dfs(self,start,goal):
        frontier = [start]        
        explored = []              
        parent = {start: None}      

        found = self.dfs_helper(start, goal, frontier, explored, parent)

        if found:
            path = []
            node = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()

            return (path, len(frontier), len(explored))

        return (None, len(frontier), len(explored))

    def dfs_helper(self, current, goal, frontier, explored, parent):
        explored.append(current)

        if current == goal:
            return True
        
        for neighbour in self.get_neighbors(current):
            if neighbour not in explored and neighbour not in frontier:
                parent[neighbour] = current
                frontier.append(neighbour)     

                if self.dfs_helper(neighbour, goal, frontier, explored, parent):
                    return True

                frontier.pop()
        return False

    def solve(self, strategy):
        """
        Solves the yantra collection puzzle using the specified strategy.

        Args:
            strategy (str): The search strategy (BFS or DFS).
        """
        final_path = []                   
        current_position = self.start      

        while self.revealed_yantra is not None:

            if strategy == "BFS":
                curr_path, frontier_count, explored_count = self.bfs(
                    current_position,
                    self.revealed_yantra
                )

            elif strategy == "DFS":
                curr_path, frontier_count, explored_count = self.dfs(
                    current_position,
                    self.revealed_yantra
                )
            else:
                return "Invalid strategy"

            if curr_path is None:
                return None, self.total_frontier_nodes, self.total_explored_nodes

            if not final_path:
                final_path.extend(curr_path)
            else:
                final_path.extend(curr_path[1:])

            self.total_frontier_nodes += frontier_count
            self.total_explored_nodes += explored_count

            current_position = self.revealed_yantra
            self.reveal_next_yantra_or_exit()

        return (final_path, self.total_frontier_nodes, self.total_explored_nodes)


if __name__ == "__main__":
    grid = [
        ['P', '.', '.', '#', 'Y2'],
        ['#', 'T', '.', '#', '.'],
        ['.', '.', 'Y1', '.', '.'],
        ['#', '.', '.', 'T', '.'],
        ['.', '.', '.', '.', 'E']
    ]

    game = YantraCollector(grid)
    strategy = "BFS"  
    solution, total_frontier, total_explored = game.solve(strategy)

    if solution:
        print("Solution Path:", solution)
        print("Total Frontier Nodes:", total_frontier)
        print("Total Explored Nodes:", total_explored)
    else:
        print("No solution found.")