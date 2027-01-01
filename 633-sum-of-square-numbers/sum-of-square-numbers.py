class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        nums=[x**2 for x in range(int(c**0.5)+1)]
        i=0
        j=len(nums)-1
        print(nums)
        while i<=j:
            total=nums[i]+nums[j]
            if total==c:
                return True
            elif total<c:
                i+=1
            else:
                j-=1
        return False


        