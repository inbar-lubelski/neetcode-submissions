class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int: 
        stack = collections.deque()
        fresh, res = 0,0
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    fresh+=1
                if grid[i][j]==2:
                    stack.append((i,j))

        if fresh==0:
            return 0
        
        while stack and fresh>0:
            for _ in range(len(stack)):
                i,j = stack.popleft()
                for ai,aj in directions:
                    row ,col = i+ai , j+aj
                    if 0<=row<len(grid) and 0<=col<len(grid[0]) and grid[row][col]==1:
                        fresh-=1
                        grid[row][col] = 2
                        stack.append((row,col))
            res+=1
        return res if fresh ==0 else -1


        
                    
        