import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        ans = piles[-1]
        low = 1
        high = piles[-1]

        while low<=high:
            mid = (low+high)//2
            rate = mid
            temp_ans = 0
            for i in piles:
                temp_ans+=math.ceil(i/rate)
                
            if temp_ans<=h:
                ans = min(ans, rate)
                high = mid-1
            elif temp_ans>h: 
                low=mid+1
        return ans

