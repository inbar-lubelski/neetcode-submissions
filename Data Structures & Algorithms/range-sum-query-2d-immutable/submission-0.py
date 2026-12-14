class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.sum_map = {} # (row,col):sum from top left 
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                cur_sum=0
                if i>0:
                    cur_sum+= self.sum_map[(i-1,j)]
                if j>0 :
                    cur_sum+= self.sum_map[(i,j-1)]
                    if i>0:
                        cur_sum-= self.sum_map[(i-1,j-1)]
                self.sum_map[(i,j)] = cur_sum + matrix[i][j]
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res = self.sum_map[(row2,col2)]
        if row1==0 and col1==0:
            return res
        if row1>0:
            res-= self.sum_map[(row1-1,col2)]
            if col1>0:
                res-=self.sum_map[(row2,col1-1)]
                res+=self.sum_map[(row1-1,col1-1)]
        else:
            res-=self.sum_map[(row2,col1-1)]
        return res
            

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)