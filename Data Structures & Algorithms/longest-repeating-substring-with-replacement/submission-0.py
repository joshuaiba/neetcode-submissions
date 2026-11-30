class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = dict()
        l = 0
        high = 0
        size = 0
        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1
            size += 1
            while (size - max(count.values())) > k:
                count[s[l]] -= 1
                l += 1
                size -= 1
            size = r - l + 1
            high = max(high, size)
        return high