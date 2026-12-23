class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        pos=neg=nums[0]
        ans=nums[0]
        for i in range(1,n):
            if nums[i]<0:
                pos,neg=neg,pos
            pos=max(nums[i],nums[i]*pos)
            neg=min(nums[i],nums[i]*neg)
            ans=max(ans,neg,pos)
            
        return ans
        