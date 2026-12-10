"""
1768. Merge Strings Alternately
https://leetcode.com/problems/merge-strings-alternately/
Easy · Array / String

Status:  solved
Pattern: Two Pointer
Time:    O(n)
Space:   O(n)
Solved:  2026-12-11
"""

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        i = j = 0

        # Take one letter from each word in turn while both have letters left.
        while i < len(word1) and j < len(word2):
            result.append(word1[i])
            result.append(word2[j])
            i += 1
            j += 1

        # Whichever word is longer, append the rest of it.
        result.append(word1[i:])
        result.append(word2[j:])

        return "".join(result)
