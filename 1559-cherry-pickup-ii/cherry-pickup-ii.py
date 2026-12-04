from functools import lru_cache
class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        @lru_cache(None)
        def func(r,c1,c2):
            if r<0 or r>=rows or c1<0 or c1>=cols or c2<0 or c2>=cols:
                return float('-inf')
            if r==rows-1:
                if c1==c2:
                    return grid[r][c1]
                else:
                    return grid[r][c1]+grid[r][c2]
            val=float('-inf')
            for d1 in (-1,0,1):
                for d2 in (-1,0,1):
                    if c1==c2:
                        val=max(val,grid[r][c1]+func(r+1,c1+d1,c2+d2))
                    else:
                        val=max(val,grid[r][c1]+grid[r][c2]+func(r+1,c1+d1,c2+d2))
            return val
        return func(0,0,cols-1)

        