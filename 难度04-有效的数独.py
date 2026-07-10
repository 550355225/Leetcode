"""
36. Valid Sudoku

Original Problem
----------------
Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be
validated according to the following rules:

1. Each row must contain the digits 1-9 without repetition.
2. Each column must contain the digits 1-9 without repetition.
3. Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9
   without repetition.

Note:
- A Sudoku board (partially filled) could be valid but is not necessarily
  solvable.
- Only the filled cells need to be validated according to the mentioned rules.


难度
----
4/10

这题不需要解数独，也不需要回溯。它只要求检查当前已经填好的数字有没有违反
“同一行、同一列、同一个 3 x 3 小宫格不能重复”的规则。


中文关键词
----------
valid:
有效的、合法的；这题里表示当前数独盘面没有违反行、列、九宫格的重复规则。

Sudoku board:
数独棋盘；这题固定是 9 x 9 的二维字符数组。

filled cells:
已填的格子；不是 "." 的格子，只有这些格子需要检查。

row:
行；横向的一排格子。

column:
列；纵向的一排格子。

sub-box:
小宫格；这题里指每个 3 x 3 的九宫格区域。

repetition:
重复；同一行、同一列或同一个 3 x 3 小宫格里出现相同数字。

solvable:
可解的；能不能最终解成完整数独。注意这题不要求判断可解性。

set:
集合；Python 里的数据结构，用来保存不重复的元素，并且可以快速判断某个元素
是否已经出现。

integer division:
整数除法；Python 中的 // 会只保留除法结果的整数部分，比如 4 // 3 等于 1。


中文逻辑
--------
遍历整个 9 x 9 棋盘。遇到 "." 时直接跳过，因为空格不需要检查。

如果当前格子是数字 c，就要同时检查它的三个身份：

1. 第 i 行是否已经出现过 c。
2. 第 j 列是否已经出现过 c。
3. 第 (i // 3, j // 3) 个 3 x 3 小宫格是否已经出现过 c。

用 seen 这个 set 记录已经出现过的身份。

例如：
("row", 0, "5") 表示第 0 行已经出现过数字 5。
("col", 3, "7") 表示第 3 列已经出现过数字 7。
("box", 1, 2, "9") 表示第 1 组行、第 2 组列的小宫格里已经出现过数字 9。

每次看到一个数字，就先构造 row、col、box 三个记录。
如果其中任何一个已经在 seen 里面，说明出现重复，直接返回 False。
如果三个都没出现过，就把它们都加入 seen，继续检查后面的格子。

全部格子都检查完，没有发现重复，就返回 True。


为什么 box 用 i // 3 和 j // 3
-------------------------------
数独的行下标是 0 到 8。

0、1、2 行属于上面一组：
0 // 3 = 0
1 // 3 = 0
2 // 3 = 0

3、4、5 行属于中间一组：
3 // 3 = 1
4 // 3 = 1
5 // 3 = 1

6、7、8 行属于下面一组：
6 // 3 = 2
7 // 3 = 2
8 // 3 = 2

列也是一样分成 0、1、2 三组。

所以 (i // 3, j // 3) 就能唯一表示当前格子属于哪个 3 x 3 小宫格。

例如位置 (4, 7)：
4 // 3 = 1
7 // 3 = 2

说明它在中间一组行、右边一组列，也就是中间偏右的 3 x 3 小宫格。


例子
----
如果第 0 行已经有一个 5：
("row", 0, "5") 已经在 seen 里。

后面又在第 0 行看到一个 5，新的 row 记录还是：
("row", 0, "5")

它已经存在，所以说明第 0 行重复，返回 False。

同理，如果两个 5 不在同一行，也不在同一列，但在同一个 3 x 3 小宫格里，
它们的 box 记录会重复，也要返回 False。


常见错误
--------
1. 把题目理解成“解数独”，其实只需要判断当前盘面是否合法。
2. 忘记跳过 "."，把空格也当成数字检查。
3. 只检查行和列，忘记检查 3 x 3 小宫格。
4. box 写成 i / 3，Python 3 中 / 会得到小数，应该用 i // 3。
5. 在 LeetCode 中使用 List 类型标注但没有导入 from typing import List。


复杂度
------
时间复杂度：O(81)
棋盘固定 9 x 9，只需要遍历 81 个格子。也可以理解为 O(1)。

空间复杂度：O(81)
seen 最多记录每个数字的行、列、宫格信息。因为棋盘大小固定，也可以理解为 O(1)。


最终代码
--------
"""


class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        seen = set()

        for i in range(9):
            for j in range(9):
                c = board[i][j]

                if c == ".":
                    continue

                row = ("row", i, c)
                col = ("col", j, c)
                box = ("box", i // 3, j // 3, c)

                if row in seen or col in seen or box in seen:
                    return False

                seen.add(row)
                seen.add(col)
                seen.add(box)

        return True
