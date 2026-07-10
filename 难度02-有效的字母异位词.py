"""
242. Valid Anagram

Original Problem
----------------
Given two strings s and t, return true if t is an anagram of s, and false
otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false

Constraints:
- 1 <= s.length, t.length <= 5 * 10^4
- s and t consist of lowercase English letters.

Follow up:
What if the inputs contain Unicode characters? How would you adapt your solution
to such a case?


难度
----
2/10

这题的核心是判断两个字符串是否包含完全相同的字符和次数。顺序不重要，
次数必须完全一样。


中文关键词
----------
valid anagram:
有效的字母异位词；两个字符串包含完全相同的字符和次数，只是顺序可以不同。

anagram:
字母异位词；由相同字母重新排列形成的字符串，例如 anagram 和 nagaram。

same frequency:
相同频率；每个字符出现次数完全一样。

sorting:
排序；把字符按固定顺序排列，用来比较两个字符串是否由相同字符组成。

Counter:
Python collections 里的计数工具，可以直接统计每个字符出现次数。

Unicode character:
Unicode 字符；比普通英文小写字母范围更大的字符集合，例如中文、emoji 或带重音字符。


本题推荐代码用法
----------------
题目限制只有小写英文字母，所以推荐使用长度为 26 的计数数组：

count = [0] * 26

这个数组的概念是：
- count[0] 代表 a 出现的次数
- count[1] 代表 b 出现的次数
- count[25] 代表 z 出现的次数

把当前字母 ch 转成数组下标，用：

index = ord(ch) - ord('a')

例如：
- ch = "a" 时，index = 0
- ch = "b" 时，index = 1
- ch = "z" 时，index = 25

这题的计数逻辑可以理解成库存：
- 先遍历 s，把每个字母库存加 1。
- 再遍历 t，每遇到一个字母就扣 1。
- 如果扣之前库存已经是 0，说明 t 需要的这个字母比 s 多，返回 False。

因为开头已经检查 len(s) == len(t)，所以只要扣的过程中没有失败，就一定刚好匹配。


方法一：计数数组
----------------
这是本题推荐方法，时间复杂度 O(n)，空间复杂度 O(1)。

先检查长度：
如果两个字符串长度不同，一定不可能是字母异位词。

然后统计 s 里的字符数量，再用 t 去扣。
扣不动就返回 False。


方法二：排序
------------
也可以写成：

sorted(s) == sorted(t)

概念是：
如果两个字符串由完全相同的字符组成，那么排序后会得到一样的字符序列。

这个方法代码短，但排序需要 O(n log n) 时间。


方法三：Unicode 情况
--------------------
如果输入不限于小写英文字母，比如可能包含中文、emoji、符号或大写字母，
就不能使用长度为 26 的数组。

这时应该使用字典或 Counter：

from collections import Counter
Counter(s) == Counter(t)

Counter 的好处是可以统计任意字符，不需要提前知道字符范围。


常见错误
--------
1. 忘记先判断长度是否相同。
2. 把 anagram 理解成字符种类相同，忽略了出现次数。
3. 用 set 判断会丢失重复次数，例如 "aab" 和 "ab" 不能只看集合。
4. 题目限定 a-z 时可以用 26 位数组；如果输入范围变成 Unicode，要改用字典或 Counter。
5. 直接用 ord(ch) 当下标会得到 97、98 这样的编号，长度为 26 的数组会越界。


复杂度
------
计数数组方法：
时间复杂度：O(n)
空间复杂度：O(1)

排序方法：
时间复杂度：O(n log n)
空间复杂度：通常 O(n)，取决于排序实现。


最终代码
--------
"""


class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False

        count = [0] * 26

        for ch in s:
            count[ord(ch) - ord('a')] += 1

        for ch in t:
            index = ord(ch) - ord('a')

            if count[index] == 0:
                return False

            count[index] -= 1

        return True
