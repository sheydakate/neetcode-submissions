class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board) , len(board[0])

        def dfs(r, c, i): #taking row, col and index for word

            if i == len(word): #if we've reached the end of word
                return True
            
            #if there's a mistmatch
            if (c < 0 or c >= COLS or r < 0 or r >= ROWS or 
                word[i] != board[r][c] or board[r][c] == '#'):
                return False
            
            board[r][c] = '#'  #mark visited match
            #try all different four directions
            res = ( dfs(r + 1, c, i + 1) or
                    dfs(r - 1, c, i + 1) or
                    dfs(r, c + 1, i + 1) or
                    dfs(r, c - 1, i + 1) )

            board[r][c] = word[i] #unmark after exploring
            return res #backtracking, return each dfs's return to the prev dfs

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0): #if dfs returns true
                    return True
        return False
                

        
        