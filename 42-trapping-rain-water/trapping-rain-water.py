class Solution:
    def trap(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        l_most=r_most=float('-inf')
        ans=0
        while l<=r:
            left=height[l]
            right=height[r]
            if left>l_most:
                l_most=left
            else:
                ans+=(l_most-left)
            if right>r_most:
                r_most=right
            else:
                ans+=(r_most-right)
            if left<=right:
                l+=1
            else:
                r-=1
        return ans

        