class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        ans=[1]*n
        prod=1
        for i in range(n):
            ans[i]=prod
            prod=nums[i]*prod
        prod2=1
        print(ans)
        for j in range(n-1,-1,-1):
            ans[j]*=prod2
            prod2=nums[j]*prod2
        return ans

        