class Solution:
    def trap(self, height: List[int]) -> int:
        prefLeft = [height[0]]
        prefRight = [height[-1]]
        res = 0

        currMax = 0
        for i in range(1, len(height)):
            # adding max height to the left of the current position
            prefLeft.append(max(prefLeft[-1],currMax))
            # updating the value of current maximum in the left
            currMax = max(currMax,height[i])

        currMax = 0
        for i in range(len(height)-2,-1,-1):
            # adding max height to the right of the current position
            prefRight.append(max(prefRight[-1],currMax))
            # updating the value of current maximum in the right
            currMax = max(currMax,height[i])
        
        for i in range(len(height)):
            waterStored = min(prefLeft[i], prefRight[len(prefRight)-1-i]) - height[i]

            if waterStored > 0:
                res += waterStored
        return res
        

