"""
6. Zigzag Conversion

Original Problem Summary
------------------------
Given a string s and an integer numRows, write the characters of s in a
zigzag pattern with numRows rows. Then read the pattern row by row and return
the resulting string.

Example 1:
Input: s = "PAYPALISHIRING", numRows = 3
Output: "PAHNAPLSIIGYIR"

Example 2:
Input: s = "PAYPALISHIRING", numRows = 4
Output: "PINALSIGYAHRPI"

Example 3:
Input: s = "A", numRows = 1
Output: "A"

Constraints:
- 1 <= s.length <= 1000
- s consists of English letters, ',' and '.'
- 1 <= numRows <= 1000


难度
----
4/10

这题不需要复杂算法，但对新手来说容易卡在两个地方：
第一，怎么把字符放进正确的行；
第二，什么时候从“向下走”改成“向上走”。


中文关键词
----------
zigzag:
Z 字形；先向下走到最后一行，再斜着向上走，反复形成折线路径。

conversion:
转换；把原字符串按照题目规则重新排列成另一个字符串。

pattern:
模式；题目里指字符摆放成的固定形状或规律。

fixed font:
等宽字体；每个字符占同样宽度，方便看清 Z 字形排布。

legibility:
可读性；文字或图形是否容易看清楚。

read line by line:
按行读取；把每一行从左到右读出来，再依次拼接成答案。


中文逻辑
--------
题目给一个字符串 s 和行数 numRows。
我们要把字符串按 Z 字形摆放，然后按行读取。

关键点是：不用真的创建二维表，也不用把空格画出来。
因为最终答案只关心每一行有哪些字符。

所以我们可以准备 numRows 个字符串，每个字符串代表一行。
然后从左到右遍历 s 中的每个字符，把它放到当前行。

需要两个变量：

currentRow:
当前字符应该放到第几行。Python 下标从 0 开始，所以行号是
0 到 numRows - 1。

direction:
当前移动方向。
direction = 1 表示下一步往下一行走。
direction = -1 表示下一步往上一行走。

例如 numRows = 3 时，行号应该这样变化：

0 -> 1 -> 2 -> 1 -> 0 -> 1 -> 2 -> 1 ...

也就是说：

- 到第 0 行时，下一步要往下走，所以 direction = 1
- 到最后一行时，下一步要往上走，所以 direction = -1

遍历结束后，把所有行拼接起来，就是答案。


例子拆解
--------
s = "PAYPALISHIRING", numRows = 3

行号变化：

P 放第 0 行
A 放第 1 行
Y 放第 2 行
P 放第 1 行
A 放第 0 行
L 放第 1 行
I 放第 2 行
...

最后每一行大概是：

第 0 行: PAHN
第 1 行: APLSIIG
第 2 行: YIR

拼接：

PAHN + APLSIIG + YIR = PAHNAPLSIIGYIR


常见错误
--------
1. 忘记处理 numRows == 1
   只有一行时，没有上下移动，直接返回 s。

2. 把每个字符加到所有行
   每个字符只应该放到 currentRow 这一行，不是每一行都放。

3. 方向切换时机写错
   到第 0 行要向下，到最后一行要向上。

4. 使用 len(numRows)
   numRows 是整数，不能用 len()。

5. 拼接行时漏掉最后一行
   range(numRows) 会包含 0 到 numRows - 1，刚好覆盖所有行。


最终代码
--------
"""


class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1:
            return s

        rows = [""] * numRows
        currentRow = 0
        direction = 1

        for letter in s:
            rows[currentRow] += letter

            if currentRow == 0:
                direction = 1
            elif currentRow == numRows - 1:
                direction = -1

            currentRow += direction

        return "".join(rows)
