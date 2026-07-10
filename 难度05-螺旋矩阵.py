"""
54. Spiral Matrix

Original Problem
----------------
Given an m x n matrix, return all elements of the matrix in spiral order.

Example 1:
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]

Example 2:
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]


难度
----
5/10

这题本身不是复杂算法，关键是边界控制。矩阵可能不是正方形，也可能只剩一行
或一列，所以走下边和左边之前要判断边界，避免重复加入元素。


中文关键词
----------
matrix:
矩阵；二维数组，可以理解为有行和列的表格。

m x n:
m 行 n 列；m 表示行数，n 表示列数。

elements:
元素；矩阵里的每一个数字。

spiral order:
螺旋顺序；按右、下、左、上的方向一圈一圈向里面走。

boundary:
边界；当前还没有走过的最上、最下、最左、最右范围。

top:
上边界；当前还没有遍历的第一行。

bottom:
下边界；当前还没有遍历的最后一行。

left:
左边界；当前还没有遍历的第一列。

right:
右边界；当前还没有遍历的最后一列。


中文逻辑
--------
用四个变量表示当前还没有遍历的范围：

top 表示上边界。
bottom 表示下边界。
left 表示左边界。
right 表示右边界。

一开始：
top = 0
bottom = len(matrix) - 1
left = 0
right = len(matrix[0]) - 1

然后按固定顺序走一圈：

1. 走上边：从左到右，遍历 matrix[top][left ... right]。
   走完后 top += 1，因为这一行已经用过了。

2. 走右边：从上到下，遍历 matrix[top ... bottom][right]。
   走完后 right -= 1，因为这一列已经用过了。

3. 如果 top <= bottom，走下边：从右到左，遍历 matrix[bottom][right ... left]。
   走完后 bottom -= 1。

4. 如果 left <= right，走左边：从下到上，遍历 matrix[bottom ... top][left]。
   走完后 left += 1。

只要 top <= bottom 且 left <= right，就说明里面还有没走过的区域，继续下一圈。


为什么要加 if 判断
------------------
矩阵可能只剩一行或一列。

例如：
matrix = [[1,2,3]]

走完上边以后，top 已经超过 bottom。
如果这时还继续走下边，就会把同一行重复加入一次。

所以走下边之前要检查：
top <= bottom

同理，走左边之前要检查：
left <= right

这两个判断是防止重复遍历的关键。


例子
----
matrix =
[
  [1,  2,  3,  4],
  [5,  6,  7,  8],
  [9, 10, 11, 12]
]

第一圈：
上边：1, 2, 3, 4
右边：8, 12
下边：11, 10, 9
左边：5

边界向内收缩后，只剩：
6, 7

第二圈：
上边：6, 7

最终结果：
[1,2,3,4,8,12,11,10,9,5,6,7]


常见错误
--------
1. 忘记矩阵不一定是正方形，只按 n x n 处理。
2. 走完上边后没有 top += 1，导致重复遍历。
3. 走完右边后没有 right -= 1，导致重复遍历。
4. 走下边之前没有判断 top <= bottom，单行矩阵会重复。
5. 走左边之前没有判断 left <= right，单列矩阵会重复。
6. range 反向遍历时边界写错，比如忘记 left - 1。


复杂度
------
时间复杂度：O(m * n)
矩阵里的每个元素都会被加入结果一次。

空间复杂度：O(1)
除了返回结果 res 以外，只用了 top、bottom、left、right 等常数变量。
如果把返回结果也算入空间，则是 O(m * n)。


最终代码
--------
"""


class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        res = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                res.append(matrix[top][j])
            top += 1

            for i in range(top, bottom + 1):
                res.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for j in range(right, left - 1, -1):
                    res.append(matrix[bottom][j])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, -1):
                    res.append(matrix[i][left])
                left += 1

        return res
