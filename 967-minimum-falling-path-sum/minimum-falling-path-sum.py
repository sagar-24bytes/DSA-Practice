from functools import lru_cache
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        
        n=len(matrix)
        @lru_cache(None)
        def func(r,c):
            if r>=n or c<0 or c>=n:
                return float('inf')
            if r==n-1:
                return matrix[r][c]
            
            val=float('inf')
            for col in (c-1,c,c+1):
                val=min(val,func(r+1,col))
            return matrix[r][c]+val
        return min([func(0,col) for col in range(n)] )

                

        