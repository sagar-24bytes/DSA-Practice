class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        left=0
        right=int(c**0.5)
        while left<=right:
            t=(left**2)+(right**2)
            if t==c:
                return True
            elif t<c:
                left+=1
            else:
                right-=1
        return False

        