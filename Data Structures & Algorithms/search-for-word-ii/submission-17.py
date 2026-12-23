# Runtime Complexity: O(t + mn + 3^l)
# Space Complexity: O(t + l)

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = {}

        for word in words:
            curr = trie
            for c in word:
                if not c in curr:
                    curr[c] = {}
                curr = curr[c]
            curr['.'] = {}

        res = []

        def dfs(i, j, trie, word):
            if i < 0 or i == len(board) or j < 0 or j == len(board[0]) or not board[i][j] in trie:
                return

            letter = board[i][j]
            word.append(letter)

            if '.' in trie[letter]:
                res.append(''.join(word))
                del trie[letter]['.']
                
            board[i][j] = '#'

            dfs(i+1, j, trie[letter], word)
            dfs(i, j+1, trie[letter], word)
            dfs(i, j-1, trie[letter], word)
            dfs(i-1, j, trie[letter], word)

            board[i][j] = letter
            word.pop()
            
            return

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] in trie:
                    dfs(i, j, trie, [])

        return res

