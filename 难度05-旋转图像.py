"""
48. Rotate Image

Original Problem
----------------
You are given an n x n 2D matrix representing an image, rotate the image by
90 degrees (clockwise).

You have to rotate the image in-place, which means you have to modify the input
2D matrix directly. DO NOT allocate another 2D matrix and do the rotation.

Example 1:
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]

Example 2:
Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]


难度
----
5/10

这题的关键不是旋转图片本身，而是理解“原地修改”。不能新建另一个二维矩阵来
保存答案。常用做法是先转置矩阵，再反转每一行。


中文关键词
----------
rotate image:
旋转图像；这题里把 n x n 矩阵顺时针旋转 90 度。

n x n:
n 行 n 列；行数和列数相等的正方形矩阵。

2D matrix:
二维矩阵；用二维数组表示的表格结构。

90 degrees:
90 度；四分之一个整圆，这题要求顺时针转 90 度。

clockwise:
顺时针方向；像钟表指针转动的方向。

in-place:
原地修改；不要 return 新矩阵，而是直接修改传入的 matrix。

transpose:
转置；把矩阵沿主对角线翻转，使 matrix[i][j] 和 matrix[j][i] 交换。

reverse row:
反转每一行；把一行里的元素左右交换顺序。


中文逻辑
--------
顺时针旋转 90 度可以分成两步：

1. 先转置矩阵。
2. 再反转每一行。

原矩阵：
1 2 3
4 5 6
7 8 9

第一步，沿主对角线转置：
1 4 7
2 5 8
3 6 9

第二步，反转每一行：
7 4 1
8 5 2
9 6 3

这就是顺时针旋转 90 度后的结果。


转置为什么只遍历一半
--------------------
转置是交换 matrix[i][j] 和 matrix[j][i]。

例如：
matrix[0][1] 和 matrix[1][0] 交换，也就是 2 和 4 交换。
matrix[0][2] 和 matrix[2][0] 交换，也就是 3 和 7 交换。
matrix[1][2] 和 matrix[2][1] 交换，也就是 6 和 8 交换。

这些位置都在主对角线右上方，也就是 j > i。

所以代码写成：
for j in range(i + 1, n)

只交换右上半部分。每次交换时，左下半部分对应位置也会一起被换掉。
如果再遍历左下半部分，就会交换第二次，把矩阵换回原样。

主对角线上的数字也不用交换，因为 matrix[i][i] 是自己和自己换。


为什么 reverse 是原地修改
-------------------------
matrix[i].reverse() 会直接把第 i 行左右反转。

例如：
[1, 4, 7] 执行 reverse 后变成 [7, 4, 1]。

reverse() 不会返回新列表，它的返回值是 None。
所以不能写：
matrix[i] = matrix[i].reverse()

正确写法是：
matrix[i].reverse()


常见错误
--------
1. 新建另一个二维矩阵保存答案，违反 in-place 要求。
2. 写了 return matrix，以为题目检查返回值；实际题目检查原矩阵是否被修改。
3. 转置时从 j = 0 开始，导致交换两次又换回去。
4. 把 matrix[i].reverse() 写成 matrix[i] = matrix[i].reverse()，导致这一行变成 None。
5. 忘记这题一定是 n x n 正方形矩阵，和普通 m x n 矩阵旋转不同。


复杂度
------
时间复杂度：O(n^2)
转置要处理大约一半元素，反转每一行也要处理全部元素。

空间复杂度：O(1)
除了几个循环变量外，没有新建另一个二维矩阵。


最终代码
--------
"""


class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None
        """
        n = len(matrix)

        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for i in range(n):
            matrix[i].reverse()
