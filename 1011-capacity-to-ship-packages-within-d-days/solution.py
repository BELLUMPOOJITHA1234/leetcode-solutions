// 256 ms | 23.8 MB
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low=max(weights)
        high=sum(weights)
        while low<high:
            mid=(low+high)//2
            total=0
            count=1
            for w in weights:
                if total+w <= mid:
                    total+=w
                else:
                    count+=1
                    total=w
            if count>days:
                low=mid+1
            else:
                high=mid
        return low