# Runtime Complexity: O(n)
# Space Complexity: O(t + n)

class WordDictionary:

    class Node:
        def __init__(self):
            self.children = {}
            self.is_word = False

    def __init__(self):
        self.trie = self.Node()

    def addWord(self, word: str) -> None:

        curr = self.trie
        for c in word:
            if not c in curr.children:
                curr.children[c] = self.Node()
            curr = curr.children[c]
        curr.is_word = True

    def search(self, word: str) -> bool:

        def dfs(node, index):
            if len(word) == index:
                return node.is_word

            if word[index] == '.':
                found = False
                for c in node.children:
                    if dfs(node.children[c], index+1):
                        return True
                return False

            if not word[index] in node.children:
                return False

            return dfs(node.children[word[index]], index+1)

        return dfs(self.trie, 0)
        
