class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(temp, i, total):
            #Base case, target match
            if total == target:
                res.append(temp.copy())
                return 

            #Base case, exceeded total, end of list
            if total > target or i >= len(nums):
                return 
            
            #add current digit to temp
            temp.append(nums[i])
            #do dfs call on the same digit
            dfs(temp, i, total + nums[i])

            #pop last added digit
            temp.pop()
            #do dfs on next digit
            dfs(temp, i + 1, total)

        dfs([], 0, 0)

        return res