// 120 ms | 24.3 MB
class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        low=1
        high=max(nums)
        while low<high:
            mid=(low+high)//2
            total=0
            for num in nums:
                total+=math.ceil(num/mid)
            if total>threshold:
                low=mid+1
            else:
                high=mid
        return low