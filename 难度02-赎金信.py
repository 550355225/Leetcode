"""
383. Ransom Note

Original Problem
----------------
Given two strings ransomNote and magazine, return true if ransomNote can be
constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

Example 1:
Input: ransomNote = "a", magazine = "b"
Output: false

Example 2:
Input: ransomNote = "aa", magazine = "ab"
Output: false

Example 3:
Input: ransomNote = "aa", magazine = "aab"
Output: true

Constraints:
- 1 <= ransomNote.length, magazine.length <= 10^5
- ransomNote and magazine consist of lowercase English letters.


难度
----
2/10

这题的核心不是判断某个字母有没有出现过，而是判断每个字母出现的次数够不够。
因为 magazine 里的每个字母只能用一次，所以要做字符计数。


中文关键词
----------
ransom note:
赎金信；这题里表示要拼出来的目标字符串 ransomNote。

magazine:
杂志；这题里表示可用字符来源字符串 magazine。

constructed:
被构造出来；题目中表示 ransomNote 能不能由 magazine 里的字母组成。

letter:
字母；这题里每个小写英文字母都可以看作一个可消耗的字符。

only once:
只能用一次；magazine 里的同一个字母用掉以后不能再重复使用。

lowercase English letters:
小写英文字母；a 到 z 这些字母。

character count:
字符计数；统计每个字符出现多少次，用来判断数量是否足够。


本题推荐代码用法
----------------
这题只有 26 个小写英文字母，所以推荐使用长度为 26 的列表做计数数组：

count = [0] * 26

每个位置代表一个字母：
- count[0] 代表 a 的数量
- count[1] 代表 b 的数量
- count[25] 代表 z 的数量

要把字母变成 0 到 25 的下标，可以用：

index = ord(ch) - ord('a')

ord(ch) 表示当前字符的数字编号。
减去 ord('a') 是为了把 a、b、c 这些字母平移到数组下标：
- a -> 0
- b -> 1
- c -> 2

这题也可以用字典：

count[ch] = count.get(ch, 0) + 1

字典更直观，列表计数更适合只有固定小写字母范围的题。


中文逻辑
--------
先统计 magazine 里每个字母出现了几次。

然后遍历 ransomNote：
- 每需要一个字母，就去计数数组里扣掉一次。
- 如果某个字母数量已经是 0，还想继续使用，说明 magazine 不够拼出 ransomNote，
  返回 False。
- 如果 ransomNote 的所有字母都能成功扣掉，说明可以构造出来，返回 True。

例如：
ransomNote = "aa"
magazine = "ab"

magazine 里只有一个 a。
第一个 a 可以扣掉，第二个 a 扣不动，所以返回 False。

再例如：
ransomNote = "aa"
magazine = "aab"

magazine 里有两个 a。
两个 a 都能扣掉，所以返回 True。


常见错误
--------
1. 只判断字母是否存在，不判断数量。
2. 使用 set 会丢掉重复次数，不能解决这题。
3. 忘记 magazine 里的每个字母只能用一次。
4. 直接用 ord(ch) 当列表下标会变成 97、98 这样的数字，长度为 26 的列表会越界。
5. 用字符串 replace 或删除字符也能写，但数据量最大 10^5，反复改字符串效率不好。


复杂度
------
时间复杂度：O(m + n)
m 是 magazine 的长度，n 是 ransomNote 的长度。

空间复杂度：O(1)
因为只用了长度固定为 26 的计数数组。


最终代码
--------
"""


class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        if len(ransomNote) > len(magazine):
            return False

        count = [0] * 26

        for ch in magazine:
            count[ord(ch) - ord('a')] += 1

        for ch in ransomNote:
            index = ord(ch) - ord('a')

            if count[index] == 0:
                return False

            count[index] -= 1

        return True
