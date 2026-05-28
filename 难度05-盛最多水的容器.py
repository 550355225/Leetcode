"""
11. Container With Most Water

Original Problem
----------------
You are given an integer array height of length n. There are n vertical lines
drawn such that the two endpoints of the ith line are (i, 0) and
(i, height[i]).

Find two lines that together with the x-axis form a container, such that the
container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.

Example 1:
Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The max area of water the container can contain is 49.

Example 2:
Input: height = [1,1]
Output: 1

Constraints:
- n == height.length
- 2 <= n <= 10^5
- 0 <= height[i] <= 10^4


难度
----
5/10

这题是中等题，但比“接雨水”简单。它只需要选两根柱子形成一个容器，
不用计算每个位置能接多少水。核心是双指针：左边一个指针，右边一个指针，
每次计算当前面积，然后移动较矮的那一边。


中文关键词
----------
container with most water:
盛最多水的容器；从数组中选两根柱子，让它们和 x 轴围成能装最多水的容器。

vertical lines:
垂直线；这题里每个 height[i] 表示一根从 x 轴向上画出的竖线。

endpoints:
端点；线段的两个端点，这题中第 i 根线从 (i, 0) 到 (i, height[i])。

x-axis:
x 轴；容器的底边，宽度由两个下标之间的距离决定。

maximum amount:
最大数量；这题里表示容器最多可以装多少水。

slant:
倾斜；题目说不能倾斜容器，所以两边必须保持垂直。

two pointers:
双指针；通常用两个下标从不同位置扫描数组或字符串。

shorter line:
较短的线；容器水位由左右两根线中较矮的一根决定。


中文逻辑
--------
这题给的是一个高度数组 height。每个位置 i 有一根柱子，高度是 height[i]。
我们要从里面选两根柱子，和 x 轴一起形成一个容器，让面积最大。

容器面积的公式是：

area = width * h

其中：
width = right - left
h = min(height[left], height[right])

为什么高度取较矮的那根？
因为水不能超过短边。左边高 8，右边高 7 时，水最多只能装到 7。


双指针思路
----------
先让两个指针站在最两边：

left = 0
right = len(height) - 1

这样一开始宽度最大。

每一轮：
1. 计算当前宽度 width = right - left。
2. 计算当前有效高度 h = min(height[left], height[right])。
3. 面积 area = width * h。
4. 用 maxArea 记录目前见过的最大面积。
5. 移动较矮的那根柱子。

移动规则：
- 如果 height[left] < height[right]，移动 left。
- 如果 height[left] > height[right]，移动 right。
- 如果两边一样高，移动任意一边都可以。


为什么移动较矮的一边
--------------------
当前面积由两个东西决定：
1. 宽度。
2. 两边较矮柱子的高度。

当 left 和 right 往中间移动时，宽度一定会变小。
所以想让面积变大，只能希望高度变大。

如果当前左边更矮：
height[left] < height[right]

这时水位被左边限制住。移动右边那根较高的柱子没有意义：
宽度会变小，短板还是左边，面积不可能更优。

只有移动左边较矮的柱子，才有机会遇到更高的柱子，让短板变高。

所以记住：
每次移动较矮的那边。


例子拆解
--------
height = [1,8,6,2,5,4,8,3,7]

开始：
left = 0，height[left] = 1
right = 8，height[right] = 7

width = 8
h = min(1, 7) = 1
area = 8 * 1 = 8

左边更矮，移动 left。

下一轮：
left = 1，height[left] = 8
right = 8，height[right] = 7

width = 7
h = min(8, 7) = 7
area = 7 * 7 = 49

此时最大面积更新为 49。


和“接雨水”的区别
----------------
这题是 LeetCode 11，选两根柱子形成一个容器。
“接雨水”是 LeetCode 42，要计算所有柱子之间累计能接多少水。

两题都可以用双指针，但目标不同：
- 11 题：求两根柱子形成的最大面积。
- 42 题：求每个位置上方能存多少雨水的总和。


常见错误
--------
1. 把参数 height 覆盖成整数。
   错误写法：
   height = min(height[left], height[right])

   这样下一轮再写 height[left] 时，height 已经不是数组，而是整数了。
   正确做法是用另一个变量名，例如 h。

2. 返回下标而不是最大面积。
   这题要求返回 maximum amount of water，也就是面积，不是返回两根柱子的下标。

3. 移动较高的一边。
   应该移动较矮的一边，因为较矮的一边才是当前容器的短板。

4. 面积公式写错。
   宽度是 right - left，不是 right - left + 1。

5. 忘记更新最大值。
   每次计算 area 后，都要 maxArea = max(maxArea, area)。


复杂度
------
时间复杂度：O(n)
left 和 right 总共最多移动 n 次。

空间复杂度：O(1)
只用了 left、right、maxArea、width、h、area 这些变量。


最终代码
--------
"""


class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        left = 0
        right = len(height) - 1
        maxArea = 0

        while left < right:
            width = right - left

            # 当前水位由较矮的那根柱子决定。
            # 注意不要写成 height = min(...)，否则会覆盖原数组 height。
            h = min(height[left], height[right])

            area = width * h
            maxArea = max(maxArea, area)

            # 移动较矮的一边，才有机会遇到更高的柱子。
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return maxArea
