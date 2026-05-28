"""
392. Is Subsequence

Original Problem
----------------
Given two strings s and t, return true if s is a subsequence of t, or false
otherwise.

A subsequence of a string is a new string that is formed from the original
string by deleting some (can be none) of the characters without disturbing the
relative positions of the remaining characters. For example, "ace" is a
subsequence of "abcde" while "aec" is not.

Example 1:
Input: s = "abc", t = "ahbgdc"
Output: true

Example 2:
Input: s = "axc", t = "ahbgdc"
Output: false

Constraints:
- 0 <= s.length <= 100
- 0 <= t.length <= 10^4
- s and t consist only of lowercase English letters.


难度
----
2/10

这题的核心是理解“子序列”不是看字符是否都出现过，而是看字符能不能按照原来的
顺序一个个匹配上。最自然的方法是双指针。


中文关键词
----------
subsequence:
子序列；从原字符串中删除一些字符后，剩下字符保持原来相对顺序形成的新字符串。

deleting:
删除；这题里表示可以从 t 中删掉一些字符来得到 s。

disturbing:
打乱、扰乱；题目里 without disturbing 表示不能改变剩余字符原来的相对顺序。

relative positions:
相对位置；字符之间原本的前后顺序关系。

remaining characters:
剩余字符；删除一些字符以后留下来的字符。

two pointers:
双指针；通常用两个下标从不同位置扫描数组或字符串。


中文逻辑
--------
题目要判断 s 是不是 t 的子序列。

比如：
s = "abc"
t = "ahbgdc"

我们不需要让 s 连续出现在 t 里，只要按顺序能找到 a、b、c 就行。

用一个指针 i 指向 s 当前要匹配的字符：
i = 0

然后从左到右遍历 t：
- 如果当前 t 中的字符等于 s[i]，说明 s 的这个字符找到了，i 往后走。
- 如果不等，就跳过 t 的这个字符，继续往后找。
- 当 i == len(s) 时，说明 s 已经全部匹配完，返回 True。

这题最好遍历 t，而不是遍历 s 后每次简单用 in 判断。
因为 in 只能判断某个字符在不在，不能保证顺序，也不能处理重复字符用几次的问题。


错误思路对比
------------
错误写法可能是：
for ch in s:
    if ch not in t:
        return False
return True

这个会错。

反例 1：
s = "acb"
t = "abc"

a、c、b 都在 t 中，但是顺序不对，所以 s 不是 t 的子序列。

反例 2：
s = "aaa"
t = "ab"

a in t 每次都是 True，但 t 里只有一个 a，不够匹配三个 a。


常见错误
--------
1. 只判断字符是否存在，不判断顺序。
2. 忘记处理 s 为空字符串的情况。
   空字符串是任何字符串的子序列，应该返回 True。
3. 匹配成功后忘记让 i += 1。
4. 遍历 t 时访问 s[i] 前，没有确认 i 是否已经等于 len(s)。


复杂度
------
时间复杂度：O(len(t))
只需要扫描一遍 t。

空间复杂度：O(1)
只使用一个指针变量。


最终代码
--------
"""


class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # i 指向 s 中当前要匹配的字符。
        i = 0

        # 遍历 t，按顺序寻找 s 中的每个字符。
        for ch in t:
            # 如果 s 已经全部匹配完，直接返回 True。
            if i == len(s):
                return True

            # 当前字符匹配成功，就去匹配 s 的下一个字符。
            if ch == s[i]:
                i += 1

        # 遍历完 t 后，如果 i 走到 s 末尾，说明全部匹配成功。
        return i == len(s)
