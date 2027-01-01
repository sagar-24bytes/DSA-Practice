class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        n=len(shifts)
        ans=""
        tv=sum(shifts)
        total=0
        for i in range(n):
            k=tv-total
            total+=shifts[i]
            ch=chr(ord('a') + ( ord(s[i])+k-ord('a')  )%26)
            ans+=ch
        return ans

        