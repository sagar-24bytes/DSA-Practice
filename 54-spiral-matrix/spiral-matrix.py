class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        left=top=0
        cols=len(matrix[0])
        rows=len(matrix)
        bottom=rows-1
        right=cols-1
        ans=[]
        while left<=right and top<=bottom:
            for i in range(left,right+1):
                ans.append(matrix[top][i])
            top+=1
            for i in range(top,bottom+1):
                ans.append(matrix[i][right])
            right-=1
            if top<=bottom:
                for i in range(right,left-1,-1):
                    ans.append(matrix[bottom][i])
                bottom-=1
            if left<=right:
                for i in range(bottom,top-1,-1):
                    ans.append(matrix[i][left])
                left+=1
        return ans