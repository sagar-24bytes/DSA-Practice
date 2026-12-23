class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        ans=[1]
        p=r=1
        for i in range(1,n):
            p*=nums[i-1]
            ans.append(p)
        for j in range(n-2,-1,-1):
            r*=nums[j+1]
            ans[j]*=r
        return ans
        