class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW, COL =len(board), len(board[0])
      
        # r: row 0 , c: col 0 , i: goes thru word
        def dfs(r, c, i):

            #Base case, word match
            if i == len(word):
                return True
            
            #Base case, if not a match
            if (r < 0 or r >= ROW or c < 0 or c >= COL 
                or board[r][c]== '#' or board[r][c] != word[i]):
                return False
            
            board[r][c] = '#'
            res = ( dfs (r+1, c, i+1) or
                    dfs (r-1, c, i+1) or
                    dfs (r, c+1, i+1) or 
                    dfs (r, c-1, i+1) )
            
            #unmark
            board[r][c] = word[i]
            #returns last dfs call's result back to it
            return res

        for r in range(ROW):
            for c in range(COL):
                if dfs(r, c, 0):
                    return True
            
        return False

# i in range(nums) when nums is an integer
# in in range(len(nums)) when nums is a list or sequence 
