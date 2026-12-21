from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
          
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dp(k + 1, j, diff + val):
                        return True
                return False

            if j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dp(i, k + 1, diff - val):
                        return True
                return False

            if diff > 0:
                return j < m and dp(i, j + 1, diff - 1)
            if diff < 0:
                return i < n and dp(i + 1, j, diff + 1)

            return i < n and j < m and s1[i] == s2[j] and dp(i + 1, j + 1, 0)

        return dp(0, 0, 0)