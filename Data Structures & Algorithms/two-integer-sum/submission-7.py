class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # store valeues and indeces
        trackerDict = {}

        # need both index and value
        for index, value in enumerate(nums):
            # find difference and see if list has that
            diff = target - value

            if diff in trackerDict:
                return [trackerDict[diff], index]
            
            trackerDict[value] = index

# T: O(n) n for all nums
# S: O(n) for dictionary
    
