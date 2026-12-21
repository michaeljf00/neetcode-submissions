# Runtime Complexity:  O(m * (4^n))
# Space Complexity: O(n)

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        self.found = False
        def dfs(i, j, word_index):

            if i < 0 or i == len(board) or j < 0 or j == len(board[0]) or board[i][j] != word[word_index] or board[i][j] == '#':
                return

            letter = board[i][j]


            if word_index == len(word)-1:
                if board[i][j] == word[word_index]:
                    self.found = True
                return

            board[i][j] = '#'

            dfs(i+1, j, word_index+1)
            dfs(i-1, j, word_index+1)
            dfs(i, j+1, word_index+1)
            dfs(i, j-1, word_index+1)

            board[i][j] = letter

        for i in range(len(board)):
            for j in range(len(board[0])):
                if not self.found:
                    dfs(i, j, 0)

        return self.found



            