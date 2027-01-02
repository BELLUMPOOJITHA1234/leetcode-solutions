// 150 ms | 19.7 MB
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        for word in arr:
            if arr.count(word) == 1:
                k -= 1

                if k == 0:
                    return word

        return ""