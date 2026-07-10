"""
73. Set Matrix Zeroes

Original Problem
----------------
Given an m x n integer matrix matrix, if an element is 0, set its entire row
and column to 0's.

You must do it in place.

Example 1:
Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]

Example 2:
Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]


难度
----
5/10

这题的关键是不能一边扫描一边立刻清零。因为新改出来的 0 会影响后面的判断，
导致把本来不该清零的位置也清掉。正确思路是先记录哪些行和列要清零，再统一修改。


中文关键词
----------
set matrix zeroes:
矩阵置零；如果某个元素是 0，就把它所在的整行和整列都改成 0。

integer matrix:
整数矩阵；矩阵里的每个元素都是整数。

entire row:
整行；某个元素所在的那一整行。

entire column:
整列；某个元素所在的那一整列。

in-place:
原地修改；不要返回新矩阵，而是直接修改传入的 matrix。

marker:
标记；先记录哪些行和列需要被置零，后面再统一处理。

first row:
第一行；最优解里常用它记录哪些列需要置零。

first column:
第一列；最优解里常用它记录哪些行需要置零。


方法一：用 set 记录行和列
------------------------
这是最容易理解的方法。

第一遍扫描矩阵：
如果 matrix[i][j] == 0，就把 i 加入 rows，把 j 加入 cols。

rows 表示哪些行需要清零。
cols 表示哪些列需要清零。

第二遍再扫描矩阵：
如果当前 i 在 rows 里面，或者当前 j 在 cols 里面，就把 matrix[i][j] 改成 0。

这个方法能通过，逻辑清楚。
时间复杂度是 O(m * n)，空间复杂度是 O(m + n)。


方法二：用第一行和第一列做标记
------------------------------
这是更优的 O(1) 额外空间方法。

如果发现 matrix[i][j] == 0，就用：
matrix[i][0] = 0
matrix[0][j] = 0

来表示：
第 i 行需要清零。
第 j 列需要清零。

这样就不需要额外的 rows 和 cols 集合。

但是第一行和第一列本身也可能原来就有 0。
所以要先用两个变量记录：
first_row_zero 表示第一行原本有没有 0。
first_col_zero 表示第一列原本有没有 0。

整体顺序：
1. 检查第一行原本有没有 0。
2. 检查第一列原本有没有 0。
3. 从 (1, 1) 开始扫描内部区域，遇到 0 就在第一行第一列做标记。
4. 再从 (1, 1) 开始扫描内部区域，根据标记清零。
5. 最后根据 first_row_zero 和 first_col_zero 处理第一行和第一列。

第一行和第一列必须最后处理，因为它们前面还要作为标记区使用。


为什么不能立刻清零
------------------
例如：
1 1 1
1 0 1
1 1 1

看到中间的 0 后，如果立刻清零，会变成：
1 0 1
0 0 0
1 0 1

后面继续扫描时，会看到很多新改出来的 0。
这些 0 不是原始矩阵里的 0，不能再根据它们继续扩大清零范围。

所以必须先记录，再统一清零。


常见错误
--------
1. 一看到 0 就马上清整行整列，导致新产生的 0 继续污染判断。
2. 用第一行第一列做标记时，忘记额外记录第一行和第一列原本是否有 0。
3. 太早清零第一行或第一列，破坏标记信息。
4. 第二遍根据标记清零时从 0 开始扫，导致标记区被提前影响。
5. 忘记题目要求原地修改，不需要 return matrix。


复杂度
------
方法一：
时间复杂度：O(m * n)
空间复杂度：O(m + n)

方法二：
时间复杂度：O(m * n)
空间复杂度：O(1)


最终代码
--------
"""


class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None
        """
        m = len(matrix)
        n = len(matrix[0])

        first_row_zero = False
        first_col_zero = False

        for j in range(n):
            if matrix[0][j] == 0:
                first_row_zero = True

        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if first_row_zero:
            for j in range(n):
                matrix[0][j] = 0

        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0
