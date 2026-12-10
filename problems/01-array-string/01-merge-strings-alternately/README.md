# 1768. Merge Strings Alternately

🟢 **Easy** · Array / String · [Open on LeetCode](https://leetcode.com/problems/merge-strings-alternately/) · [solution.py](solution.py)

## Idea
Zip the two words together letter by letter, then append whatever is left of the longer one.

```
word1:  a   b   c   d
word2:    p   q
result: a p b q c d
              └─┴── leftover from word1
```

## Approach
1. Keep one index into each word, `i` and `j`, both starting at 0.
2. While both words still have letters, append `word1[i]` then `word2[j]` and move both indexes forward.
3. When the shorter word runs out, append `word1[i:]` and `word2[j:]`. One of them is empty, so only the leftover of the longer word is added.
4. Join the list into a string.

## Why it works
After each loop step, `result` holds exactly the first `i` letters of each word, interleaved. The loop stops as soon as one word is used up, and the slices add the rest of the other word in its original order. That is the merge the problem asks for.

## Complexity
- Time: O(n + m), since every letter is appended once.
- Space: O(n + m) for the output.

## Traps
- Building the result with `+=` on a string copies it on every step. Appending to a list and calling `"".join` once at the end avoids that.
- No special case is needed for unequal lengths: slicing past the end gives `""`, so both leftovers can be appended without checking which word is longer.
