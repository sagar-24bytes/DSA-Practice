class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n=len(nums)
        prev=nums[0]
        ans=nums[0]
        for i in range(1,n):
            curr=max(nums[i],prev+nums[i])
            ans=max(ans,curr)
            prev=curr

        return ans
        