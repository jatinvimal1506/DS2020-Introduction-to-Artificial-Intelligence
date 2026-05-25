import math #using for heursitic function
# Filename: l2.py
# Constant costs for yantra and exit cells

YANTRA_COST = 0
EXIT_COST = 0
TRAP_COST = 99999

class MinHeap: #Standard DS2030 heap implementation
    def __init__(self):
        self.heap = [] #Implementing heap as a array
    
    def upHeap(self,i):
        parent = (i-1)//2 #As the children are at 2i+1 and 2i+2 taking ceil value wil give the parent
        if i > 0 and self.heap[i] < self.heap[parent]: #check values for comaprsion and swap if child < parent
            self.heap[parent],self.heap[i] = self.heap[i],self.heap[parent]

            self.upHeap(parent)   

    def downHeap(self,i):
        smallest = i 
        left = 2*i + 1 
        right = 2*i + 2 

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]: #check if left child is smaller
            smallest = left

        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:#check if right child is smaller
            smallest = right

        if smallest !=i:
            self.heap[smallest],self.heap[i] = self.heap[i],self.heap[smallest] #if check the smaller element is not the parent itself then swap   
            self.downHeap(smallest)

    def _heapify(self):
        for i in range(len(self.heap)//2,-1,-1): #This is all the non leaf nodes that as the leaf nodes are already alone and don't have any children
            self.downHeap(i)   

    def push(self,element):
        self.heap.append(element) 
        self.upHeap(len(self.heap)-1)

    def pop(self):
        if len(self.heap) == 0: #This was the edge case that I was missing seriously I wasted like 30 misn just I did not write this condition
            return None 

        if len(self.heap) == 1:
            return self.heap.pop()

        value = self.heap[0]
        self.heap[0],self.heap[len(self.heap)-1] = self.heap[len(self.heap)-1],self.heap[0]
        self.heap.pop()
        self.downHeap(0)

        return value

    def get_min(self):  #ensure the min element is at the top by heapifying it and the return the top element
        self._heapify()
        return self.heap[0] 
    
    def __len__(self): #Magic method that is called when len is called on the object
        return len(self.heap)
    
    def get_all_nodes(self):
        return self.heap

class YantraCollector: 
    """
    YantraCollector class to solve the yantra collection puzzle with cost-based movement.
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
        ## use these variables if needed
        self.collected_yantras = 0
        self.total_frontier_nodes = 0
        self.total_explored_nodes = 0
        # self.total_cost = 0
        self.cost_map = self.initialize_cost_map()
        
    def initialize_cost_map(self):
        """
        Initializes a dictionary mapping each position to its movement cost.
        """
        cost_map = {}
        for i in range(self.n):
            for j in range(self.n):
                cell_value = self.grid[i][j]
                if isinstance(cell_value, int):  
                    cost_map[(i, j)] = cell_value
                elif cell_value == 'P':
                    cost_map[(i, j)] = 0
                elif cell_value.startswith('Y'):  
                    cost_map[(i, j)] = YANTRA_COST
                elif cell_value == 'E':  
                    cost_map[(i, j)] = EXIT_COST
                elif cell_value == 'T':
                    cost_map[(i, j)] = TRAP_COST 
                # Walls ('#') are ignored, no need to assign them a cost.
        return cost_map
    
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
                if isinstance(self.grid[i][j], str) and self.grid[i][j].startswith('Y'):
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

        return self.revealed_yantra

    def goal_test(self, position):
        """
        Checks if the given position matches the currently revealed yantra or exit.

        Args:
            position (tuple): The current position to check.

        Returns:
            bool: True if position matches revealed_yantra, False otherwise.
        """

        if self.collected_yantras<len(self.yantras):
            return position == self.revealed_yantra
            
        return position == self.exit
    
    def get_neighbors(self, position):
        """
        Generates valid neighboring positions for the given position.
        Each move has an associated movement cost, with yantras and exit having a fixed cost.

        Args:
            position (tuple): The current position (row, col).

        Returns:
            list: A list of neighboring positions [(row, col), ...]. 
                  should include all valid neighbors in the expected order.
        """ 
        neighbours = []

        n = len(self.grid) #Number of rows
        m = len(self.grid[0]) #NUmber of columns

        row,col = position

        rowdi = [-1,0,1,0]
        coldi = [0,1,0,-1] #We have to go up,right,down,left

        for i in range(4):
            new_row = row + rowdi[i] #Go to the new row index in the order (curr-1),(curr),(curr+1),(curr)
            new_col = col + coldi[i] #Go to the new colunmn index in the order (curr),(curr-1),(curr),(curr+1)

            if 0<=new_row<n and 0<=new_col<m: #This line checks whether it lies in the graph or the newrow or newcol does not go outside the graph boundaries
                curr = self.grid[new_row][new_col]

                if curr != "#": #Last lab I made mistake here by not checking the walls and made the condition inside the functions
                    neighbours.append((new_row,new_col))
        
        return neighbours #This gives the list of all the neigbours of the current cell
    

    def ucs(self, start, goal):
        frontier_list = MinHeap()
        explored_list = []
        counter = 0   #This is the toughest part to implement to be honest this is when we take the smaller counter tuple when the cost is same

        frontier_list.push((0, counter, start, [start])) # (total_cost, counter, current_node, path) 

        while len(frontier_list) != 0:
            curr_cost,curr_count, curr, path = frontier_list.pop()

            if curr in explored_list:
                continue

            explored_list.append(curr)

            if curr == goal:
                return (path, len(frontier_list), len(explored_list), curr_cost)

            for neighbour in self.get_neighbors(curr): # Check if neighbour already in frontier (to prevent duplicates)
                already_in_frontier = False #flag 
                for node in frontier_list.get_all_nodes(): #using the function to get all the nodes in heap as the heap class made has no iterative method so cannot run a for loop 
                    if node[2] == neighbour: #we are getting nodes from frontiner list and the froniter list nodes are in in the format  (total_cost, counter, current_node, path) so for comparsion we take the curr_node that is node[2]
                        already_in_frontier = True 
                        break

                if neighbour not in explored_list and not already_in_frontier: #this is where the flag is used to check wheter it is there ot not in the frontier list 
                    counter += 1 #the nodes that come before will have a lower counter value and will get popped out first 
                    new_cost = curr_cost + self.cost_map[neighbour]

                    frontier_list.push((new_cost, counter, neighbour, path + [neighbour]))

        return (None, len(frontier_list), len(explored_list), float('inf')) #None wali condition, if after all the iteration we still didn't get anything None retuen condition 

    def heuristic(self, position, goal):
        """
        Defines a heuristic function to estimate the cost from the current position to the goal-not necessarily admissible.

        Args:
            position (tuple): The current position.
            goal (tuple): The goal position.
        Returns:
            int: The estimated cost to the goal.
        """
        goalrow = goal[0]
        goalcol = goal[1]

        positionrow = position[0]
        positioncol = position[1]

        return math.log(1+abs(goalrow-positionrow),1.321+abs(goalcol-positioncol)) + math.e**((goalcol-positioncol) + (goalcol-positioncol))
        # ok so I did some reasearch and this is what we can do the heruistic adding one in the argument makes sure it does not go it zero and log property is valid
        #also base cannot be 1 or 0 so I had to add something bigger than 1 ,this really blew my mind
        
    def gbfs(self, start, goal): #same concept as ucs just some changes in the priority setting 
 
        frontier_list = MinHeap()
        explored_list = []
        counter = 0  

        frontier_list.push((self.heuristic(start, goal), counter, start, [start], 0))

        while len(frontier_list) != 0: #same thing as ucs nothing much in this part

            priority, curr_count, curr, path, curr_cost = frontier_list.pop()

            if curr in explored_list:
                continue

            explored_list.append(curr)

            if curr == goal:
                return (path, len(frontier_list), len(explored_list), curr_cost)

            for neighbour in self.get_neighbors(curr):

                already_in_frontier = False
                for item in frontier_list.get_all_nodes():
                    if item[2] == neighbour:#checking got the curr_node whether it lies in the frontier
                        already_in_frontier = True
                        break

                if neighbour not in explored_list and not already_in_frontier:#same thing as ucs

                    value = self.grid[neighbour[0]][neighbour[1]]#neighbour is a tuple so neighbour[0] will give curr_row and neighbour[1] will give curr_col

                    if isinstance(value, int):
                        move_cost = value
                    elif value == "T":
                        move_cost = 99999
                    else:
                        move_cost = 0

                    new_cost = curr_cost + move_cost #just calcuating the total cost to return in the end , otheriwise not needed as gbfs works on h(n)

                    counter += 1
                    frontier_list.push((self.heuristic(neighbour, goal),counter,neighbour,path + [neighbour],new_cost))

        return (None, len(frontier_list), len(explored_list), float('inf'))
    
    def a_star(self, start, goal):#same concept as ucs just some changes in the priority setting 

        frontier_list = MinHeap()
        explored_list = []
        counter = 0  

        frontier_list.push((self.heuristic(start, goal), counter, start, [start], 0))

        while len(frontier_list) != 0:

            priority, curr_count, curr, path, curr_cost = frontier_list.pop()

            if curr in explored_list:
                continue

            explored_list.append(curr)

            if curr == goal:
                return (path, len(frontier_list), len(explored_list), curr_cost)

            for neighbour in self.get_neighbors(curr): #these all things as same as UCS

                already_in_frontier = False
                for item in frontier_list.get_all_nodes():
                    if item[2] == neighbour:
                        already_in_frontier = True
                        break

                if neighbour not in explored_list and not already_in_frontier: #these all things as same as UCS

                    value = self.grid[neighbour[0]][neighbour[1]] #neighbour is a tuple so neighbour[0] will give curr_row and neighbour[1] will give curr_col

                    if isinstance(value, int): #now this is where we need to check the curr value if it is an integer or not beacuse for A* we need the cost from previous cell to curr_cell 
                        move_cost = value
                    elif value == "T": #If you encounter a T means cost is set to 99999
                        move_cost = 99999
                    else:
                        move_cost = 0 #This is for yantra and exit 

                    new_cost = curr_cost + move_cost #this is basically calulating updated g(n)
                    new_priority = new_cost + self.heuristic(neighbour, goal) #this is basically calculating f(n) = g(n) + h(n) 
                    counter += 1 #same as ucs
                    frontier_list.push((new_priority,counter,neighbour,path + [neighbour],new_cost))

        return (None, len(frontier_list), len(explored_list), float('inf'))


    def solve(self, strategy):
        """
        Solves the yantra collection puzzle using the specified strategy.

        Args:
            strategy (str): The search strategy to use ("UCS", "GBFS", "A*").

        Returns:
            tuple: (full_path, total_frontier_nodes, total_explored_nodes, total_cost)
                   - full_path: List of tuples representing the full path to collect all yantras and exit.
                   - total_frontier_nodes: Sum of frontier_count across all searches.
                   - total_explored_nodes: Sum of explored_count across all searches.
                   - total_cost: Total cost of the path.
        """
        full_path = [] #ok this is to store the full path 
        current_position = self.start 

        total_frontier_nodes = 0
        total_explored_nodes = 0
        total_cost = 0

        while self.revealed_yantra is not None: #until you find the exit keep finding the yantra that will lead you to exit 
   
            if strategy == "UCS":
                curr_path, frontier_count, explored_count, path_cost = self.ucs(current_position, self.revealed_yantra)

            elif strategy == "GBFS":
                curr_path, frontier_count, explored_count, path_cost = self.gbfs(current_position, self.revealed_yantra)

            elif strategy == "A*":
                curr_path, frontier_count, explored_count, path_cost = self.a_star(current_position, self.revealed_yantra)

            else:
                return "Invalid strategy"

            if curr_path is None: #If the path is None give none wali condition 
                return (None, total_frontier_nodes, total_explored_nodes, float('inf'))
            
            # Combine paths manually
            if not full_path:
                for node in curr_path:
                    full_path.append(node)
            else:
                for i in range(1, len(curr_path)): #We start the appending from 1 because the 1st tupe will already have been there because of the previous paths so to avoid duplicate
                    full_path.append(curr_path[i])

            total_frontier_nodes += frontier_count #Update the total count after each iteation 
            total_explored_nodes += explored_count
            total_cost += path_cost

            # # Move forward by gettnig next yantra
            current_position = self.revealed_yantra
            self.reveal_next_yantra_or_exit()

        return (full_path,total_frontier_nodes,total_explored_nodes,total_cost)


if __name__ == "__main__":
    grid = [
        ['P', 2, '#', 5, 'Y2'],
        ['T', 2, 3, '#', 1],
        [0, 7, 'Y1', 4, 2],
        ['#', 'T', 2, 1, 3],
        [1, 3, 0, 2, 'E']
    ]

    game = YantraCollector(grid)
    strategy = "UCS"  # or "UCS" or "GBFS" or "A*"
    result = game.solve(strategy)
    
    if result:
        full_path, total_frontier_nodes, total_explored_nodes, total_cost = result
        print("Path:", full_path)
        print("Total Frontier Nodes:", total_frontier_nodes)
        print("Total Explored Nodes:", total_explored_nodes)
        print("Total Cost:", total_cost)
    else:
        print("No solution found.")

