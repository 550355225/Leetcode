"""
55. Jump Game

Original Problem
----------------
You are given an integer array nums. You are initially positioned at the
array's first index, and each element in the array represents your maximum
jump length at that position.

Return true if you can reach the last index, or false otherwise.

Example 1:
Input: nums = [2,3,1,1,4]
Output: true
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.

Example 2:
Input: nums = [3,2,1,0,4]
Output: false
Explanation: You will always arrive at index 3 no matter what. Its maximum
jump length is 0, which makes it impossible to reach the last index.

Constraints:
- 1 <= nums.length <= 10^4
- 0 <= nums[i] <= 10^5


难度
----
5/10

这题本身代码不长，但对初学者来说，难点是理解“贪心”。
不能把所有 nums[i] 简单加起来，因为只有真正能到达的下标，它的跳跃能力才有资格使用。
也不能每次都真的跳到某个位置，因为这题只问能不能到终点，不问具体跳法。


中文关键词
----------
integer array:
整数数组；数组里的每个元素都是整数。

initially:
一开始；题目里表示你一开始站在数组的第一个下标。

positioned:
位于；题目里表示当前所在的位置或下标。

maximum jump length:
最大跳跃长度；在某个下标上，最多可以往后跳几步。

reach:
到达；题目问的是能不能到达最后一个下标。

last index:
最后一个下标；数组最右边那个位置。

otherwise:
否则；如果前面的条件不成立，就返回另一种结果。

greedy:
贪心；每一步只保留当前最有用的信息，用它继续往后推。


中文逻辑
--------
题目给我们一个数组 nums，nums[i] 表示站在下标 i 时，最多可以往右跳 nums[i] 步。
一开始我们站在下标 0，目标是判断能不能到达最后一个下标。

这题的关键是：不要真的去枚举所有跳法。

例如 nums = [2, 3, 1, 1, 4]：
从下标 0 可以跳到下标 1 或下标 2。
如果继续把所有可能路线都试下去，会变成很多分支。
但题目只问能不能到，不问最短路径，也不要求返回具体怎么跳。
所以我们只需要记录“当前最远能到哪里”。


方法一：正向贪心，维护最远可达位置
----------------------------------
定义：

- farthest：目前为止，能够到达的最远下标。

从左往右遍历每个下标 i。

每到一个位置，先判断：

1. 如果 i > farthest，说明当前位置已经超过了我们能到达的最远范围。
   也就是说，i 这个位置根本踩不到。
   既然踩不到，它的 nums[i] 就不能使用，直接返回 False。

2. 如果 i <= farthest，说明当前位置可以到达。
   那么从当前位置 i 出发，最远可以到 i + nums[i]。
   用它更新 farthest：

   farthest = max(farthest, i + nums[i])

为什么是 i + nums[i]？

因为 nums[i] 表示“从当前位置最多跳几步”，不是表示“能到哪个下标”。
如果 i = 3，nums[i] = 1，那么最远能到的是 3 + 1 = 4。

为什么不能把前面的 nums[i] 全部加起来？

因为只有能到达的位置才有资格使用。
比如 nums = [1, 0, 100]：
如果把所有值加起来，会得到 101，好像很远。
但真实情况是：

- 从下标 0 最多只能跳到下标 1。
- 下标 1 的值是 0，卡住。
- 下标 2 的 100 根本到不了，所以不能算。

所以 farthest 不是总步数，而是“目前覆盖到的最远下标”。

举例 nums = [2, 3, 1, 1, 4]：

- 初始 farthest = 0
- i = 0，可以到达，0 + nums[0] = 2，farthest 更新为 2
- i = 1，可以到达，1 + nums[1] = 4，farthest 更新为 4
- farthest 已经到达最后一个下标，所以可以返回 True

这个方法的时间复杂度是 O(n)，空间复杂度是 O(1)。


方法二：反向贪心，维护当前目标位置
----------------------------------
也可以从右往左想。

定义：

- target：当前需要到达的目标位置。

一开始：

target = len(nums) - 1

因为我们最终想要到达最后一个下标。

然后从倒数第二个下标开始，往左检查每个位置 i：

- 如果 i + nums[i] >= target，说明从 i 可以跳到当前目标 target。
- 既然从 i 能到 target，那么以后只要能到 i，就能到最终终点。
- 所以把 target 更新成 i。

最后检查：

target == 0

如果 target 能一路退回到 0，说明从起点可以到达终点。
如果 target 没能退回 0，说明起点无法连接到最终目标。

举例 nums = [2, 3, 1, 1, 4]：

- 初始 target = 4
- i = 3，3 + nums[3] = 4，可以到 target，所以 target = 3
- i = 2，2 + nums[2] = 3，可以到 target，所以 target = 2
- i = 1，1 + nums[1] = 4，可以到 target，所以 target = 1
- i = 0，0 + nums[0] = 2，可以到 target，所以 target = 0
- 最后 target == 0，返回 True

这个方法也是 O(n) 时间，O(1) 空间。

正向方法是在问：

我目前最远能走到哪里？

反向方法是在问：

谁能把我送到终点？

两种写法复杂度一样。正向写法更直观，反向写法也很简洁。


常见错误
--------
1. 从 i = 1 开始遍历，漏掉 nums[0] 的跳跃能力。

2. 把 nums[i] 当成“能到达的下标”，忘了真正能到达的是 i + nums[i]。

3. 把所有 nums[i] 直接加起来。
   这样会错误使用那些根本到不了的位置。

4. 每次都真的跳最大步数。
   比如 nums = [2, 5, 0, 0, 0, 0]，从 0 直接跳到 2 会卡住，
   但跳到 1 就能到终点。

5. Python 里布尔值要写 True 和 False，不能写 true 或 false。


最终代码
--------
"""


class Solution(object):
    def canJump(self, nums):
        """
        方法一：正向贪心。

        :type nums: List[int]
        :rtype: bool
        """
        farthest = 0

        for i in range(len(nums)):
            if i > farthest:
                return False

            farthest = max(farthest, i + nums[i])

            if farthest >= len(nums) - 1:
                return True

        return True


class SolutionReverse(object):
    def canJump(self, nums):
        """
        方法二：反向贪心。

        :type nums: List[int]
        :rtype: bool
        """
        target = len(nums) - 1

        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= target:
                target = i

        return target == 0
