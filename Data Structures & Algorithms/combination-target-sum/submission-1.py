class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, temp, total):
            #Base case 1
            if total == target:
                res.append(temp.copy())
                return 
            
            #Base case 2
            if i >= len(nums) or total > target:
                return

            #dfs call 1
            temp.append(nums[i]) #add num at index 0
            dfs(i, temp, total + nums[i]) #keep adding it, update total

            #dfs call 2
            temp.pop()
            dfs(i+1, temp, total)

        #index, temp stack, total
        dfs(0, [], 0)
    
        return res