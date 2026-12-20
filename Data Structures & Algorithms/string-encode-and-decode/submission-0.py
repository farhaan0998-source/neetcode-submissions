class Solution:

    def encode(self, strs: List[str]) -> str:
        res=[]
        for i in strs:
            res.append(str(len(i)))
            res.append("#")
            res.append(i)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            lens=int(s[i:j])
            j+=1
            i=j
            j=i+lens
            res.append(s[i:j])
            i=j
        return res