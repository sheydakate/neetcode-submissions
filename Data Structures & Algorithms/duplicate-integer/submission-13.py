class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        #create a set
        myset = set()

        #check to see if number in set, if not, add it 
        for n in nums:
            if n in myset:
                return True
            myset.add(n)
        
        return False
