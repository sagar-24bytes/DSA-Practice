class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        table={}
        val=97
        for ch in key:
            if ch.isalpha() and ch not in table:
                table[ch]=chr(val)
                val+=1
        ans=""
        for ch in message:
            if ch==" ":
                ans+=" "
            else:
                ans+=table[ch]
        return ans