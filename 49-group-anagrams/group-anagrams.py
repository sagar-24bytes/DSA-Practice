class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen={}
        for s in strs:
            x="".join(sorted(s))
            seen.setdefault(x,[]).append(s)
        ans=list(seen.values())
        return ans

        