// 1 ms | 19.2 MB
class Solution:
    def replaceDigits(self, s: str) -> str:
        a=list(s)
        for i in range(1,len(a),2):
            x=int(a[i])
            a[i]=chr(ord(a[i-1])+x)
        return "".join(a)