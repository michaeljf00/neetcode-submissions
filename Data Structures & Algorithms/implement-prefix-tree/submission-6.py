# Runtime Complexity: O(n)
# Space Comexpliy: O(t)

class PrefixTree:

    def __init__(self):
        self.tree = {}

    def insert(self, word: str) -> None:
        
        def dfs(table, i):

            if not word[i] in table:
                table[word[i]] = { }

            if i == len(word)-1:
                table[word[i]]['#'] = {}
                return
            
            dfs(table[word[i]], i+1)

        dfs(self.tree, 0)

    def search(self, word: str) -> bool:

        def dfs(table, i):
            if i == len(word)-1:
                if word[i] in table and '#' in table[word[i]]:
                    return True
                return False

            if not word[i] in table:
                return False

            return dfs(table[word[i]], i+1)

        return dfs(self.tree, 0)
        

    def startsWith(self, prefix: str) -> bool:

        def dfs(table, i):
            if i == len(prefix)-1 and prefix[i] in table:
                return True

            if not prefix[i] in table:
                return False

            return dfs(table[prefix[i]], i+1)

        return dfs(self.tree, 0)
        
        