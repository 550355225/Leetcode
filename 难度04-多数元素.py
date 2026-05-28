"""
169. Majority Element

Original Problem
----------------
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than floor(n / 2) times.
You may assume that the majority element always exists in the array.

Example 1:
Input: nums = [3,2,3]
Output: 3

Example 2:
Input: nums = [2,2,1,1,1,2,2]
Output: 2

Constraints:
- n == nums.length
- 1 <= n <= 5 * 10^4
- -10^9 <= nums[i] <= 10^9
- The input is generated such that a majority element will exist in the array.

Follow-up:
Could you solve the problem in linear time and in O(1) space?


难度
----
4/10

这题如果用字典统计出现次数，是比较直观的简单题。
但 follow-up 要求 O(1) 额外空间，需要理解 Boyer-Moore 投票算法。
投票法的代码很短，但思想对初学者有一点抽象，所以整体评为 4/10。


中文关键词
----------
majority element:
多数元素；出现次数超过数组长度一半的元素。

more than:
超过；大于。题目里 more than n / 2 times 表示出现次数严格大于一半。

floor(n / 2):
向下取整后的 n / 2。比如 n = 7 时，floor(7 / 2) = 3。
多数元素需要出现超过 3 次，也就是至少 4 次。

assume:
假设；可以认为。题目里表示多数元素一定存在，不需要处理不存在的情况。

exists:
存在。题目里表示数组里一定有一个多数元素。

linear time:
线性时间。通常表示时间复杂度为 O(n)，遍历一遍或常数遍。

O(1) space:
常数额外空间。表示不能随着输入变大而使用更多额外内存。


解法一：字典统计法
------------------
这个方法最直观。
我们创建一个字典 count，用来记录每个数字出现了多少次。

字典可以理解为：
数字 -> 出现次数

比如：
nums = [2, 2, 1]

统计后得到：
{2: 2, 1: 1}

代码里常见这一句：
count[num] = count.get(num, 0) + 1

其中 count[num] 表示字典中 key 为 num 的值，也就是 num 当前出现了几次。
count.get(num, 0) 表示：如果 num 已经在字典里，就取出它原来的次数；如果 num 还不在字典里，就先当作 0 次。
然后 + 1，表示当前又遇到了 num 一次。

每次更新完次数后，判断它是否超过 len(nums) // 2。
如果超过，就说明它是多数元素，可以直接返回。

为什么可以直接返回？
因为题目保证多数元素一定存在，而且多数元素的定义就是出现次数超过数组长度的一半。
一旦某个数字已经超过一半，它一定就是答案。

复杂度：
时间复杂度 O(n)，因为最多遍历一遍 nums。
空间复杂度 O(n)，因为最坏情况下字典里会存很多不同的数字。


解法一代码
----------
"""


class SolutionDict(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

            if count[num] > len(nums) // 2:
                return num


"""
解法二：Boyer-Moore 投票算法
---------------------------
这个方法是 follow-up 想要的最优解。
它可以做到：
时间复杂度 O(n)
空间复杂度 O(1)

它的核心思想可以用“抵消”来理解。

多数元素出现次数超过数组长度的一半。
这意味着：即使我们每次拿一个多数元素和一个非多数元素互相抵消，最后多数元素也一定还能剩下来。

比如：
nums = [2, 2, 1, 1, 1, 2, 2]

2 出现了 4 次，其他数字总共出现了 3 次。
2 的数量比其他所有数字加起来还多。
所以一对一抵消后，最后剩下的一定还是 2。

投票算法用两个变量：
- candidate 表示当前候选多数元素。
- count 表示当前 candidate 的票数。

遍历 nums：
如果 count == 0，说明当前没有候选人，就把当前 num 设为 candidate。

然后判断：
如果 num == candidate，说明当前数字支持候选人，count += 1。
如果 num != candidate，说明当前数字反对候选人，count -= 1。

当 count 被减到 0，表示当前 candidate 和一些不同数字已经互相抵消完了。
下一轮遇到新数字时，就重新选择 candidate。

因为题目保证多数元素一定存在，所以最终留下来的 candidate 就是答案。

注意：
这不是在真正统计 candidate 出现了多少次。
count 更像是“当前候选人在抵消过程中的净票数”。

复杂度：
时间复杂度 O(n)，因为只遍历一遍 nums。
空间复杂度 O(1)，因为只用了 candidate 和 count 两个变量。


解法二代码
----------
"""


class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        candidate = None
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1

        return candidate


"""
易错点
------
1. 字典法里直接返回字典第一个 key。
   第一个出现的数字不一定是多数元素。必须看出现次数是否超过 len(nums) // 2。

2. 不理解 count.get(num, 0)。
   它表示如果 num 不在字典里，先把出现次数当成 0，再加 1。

3. 把 majority element 理解成出现次数最多。
   本题更强：多数元素必须出现超过 n / 2 次。

4. 投票法里把 count 当成真实出现次数。
   count 不是总出现次数，而是候选元素和其他元素互相抵消后的净票数。

5. 忘记题目保证多数元素一定存在。
   因为有这个保证，投票法最后可以直接返回 candidate，不需要再验证一遍。
"""


if __name__ == "__main__":
    nums = [2, 2, 1, 1, 1, 2, 2]
    print(SolutionDict().majorityElement(nums))
    print(Solution().majorityElement(nums))
