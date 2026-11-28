class Solution:
    def numTrees(self, n: int) -> int:
        cache_of_trees = [1] * (n + 1)

        for nodes in range(2, n + 1):
            res = 0
            for root in range(1, nodes + 1):
                left = root - 1
                right = nodes - root
                res += cache_of_trees[left] * cache_of_trees[right]
            cache_of_trees[nodes] = res

        return cache_of_trees[n]
