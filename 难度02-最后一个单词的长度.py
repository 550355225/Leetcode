"""
58. Length of Last Word

Original Problem
----------------
Given a string s consisting of words and spaces, return the length of the last
word in the string.

A word is a maximal substring consisting of non-space characters only.

Example 1:
Input: s = "Hello World"
Output: 5
Explanation: The last word is "World" with length 5.

Example 2:
Input: s = "   fly me   to   the moon  "
Output: 4
Explanation: The last word is "moon" with length 4.

Example 3:
Input: s = "luffy is still joyboy"
Output: 6
Explanation: The last word is "joyboy" with length 6.

Constraints:
- 1 <= s.length <= 10^4
- s consists of only English letters and spaces ' '.
- There will be at least one word in s.


难度
----
2/10

这题是简单题。
核心是从右往左处理：先跳过末尾空格，再统计最后一个单词长度。


中文关键词
----------
length of last word:
最后一个单词的长度；题目要求返回字符串中最后一个单词有多少个字符。

string:
字符串；由字符组成的一段文本。

words and spaces:
单词和空格；这题的字符串只由英文单词字符和空格组成。

last word:
最后一个单词；忽略末尾空格后，最右边的那一段非空格字符。

maximal substring:
最大子串；尽可能长的一段连续字符，这题里指连续的非空格字符。

non-space characters:
非空格字符；不是空格的字符，也就是单词里的字母。


中文逻辑
--------
题目给一个字符串 s，里面有英文单词和空格。
要返回最后一个单词的长度。

注意末尾可能有空格。

例如：

s = "   fly me   to   the moon  "

最后真正的单词是 moon，不是末尾空格。
所以答案是 4。

最直接的做法是从右往左扫描：

第一步：跳过末尾空格。
第二步：开始数最后一个单词的字符。
第三步：遇到空格，说明最后一个单词结束，停止。


你的原始思路
------------
你的方向是对的：从字符串末尾往前找最后一个单词。

需要注意几个细节：

1. 下标要从 len(s) - 1 开始。
   因为字符串最后一个合法下标是 len(s) - 1，不是 len(s)。

2. 判断空格要写 " "。
   "" 是空字符串，不是空格字符。

3. 不需要 detect 变量。
   用两个 while 就能自然表达两个步骤：先跳空格，再数单词。


方法一：两段 while，推荐提交
---------------------------
先让 i 指向最后一个字符：

i = len(s) - 1

第一段 while：

while i >= 0 and s[i] == " ":
    i -= 1

这段只负责跳过末尾空格。

第二段 while：

while i >= 0 and s[i] != " ":
    count += 1
    i -= 1

这段只负责统计最后一个单词长度。

两个 while 是顺序执行的：

第一个 while 结束以后，不会重新回去跑第一个。
程序继续往下进入第二个 while。
第二个 while 结束以后，直接 return count。

第二个 while 停止有两种情况：

1. 遇到空格。
   说明最后一个单词的左边界到了。

2. i < 0。
   说明整个字符串已经从右往左数完了，比如 s = "Hello"。


例子
----
s = "Hello World"

最后一个字符是 d，不是空格，所以第一段 while 不动。

第二段 while 开始数：

d -> count = 1
l -> count = 2
r -> count = 3
o -> count = 4
W -> count = 5

再往左遇到空格，循环停止。

返回 5。


常见错误
--------
1. 从 len(s) 开始访问字符串。
   这样会越界，应该从 len(s) - 1 开始。

2. 把空格写成 ""。
   空格是 " "，空字符串是 ""，两者不一样。

3. 没有先跳过末尾空格。
   如果 s = "Hello World  "，直接数会从空格开始，得到错误结果。

4. 以为第二个 while 会跑完后回到第一个 while。
   实际上程序是从上到下执行，第一个结束后就进入第二个，第二个结束后 return。


最终 Python 解法
----------------
"""


class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        i = len(s) - 1
        count = 0

        while i >= 0 and s[i] == " ":
            i -= 1

        while i >= 0 and s[i] != " ":
            count += 1
            i -= 1

        return count
