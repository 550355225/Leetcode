"""
88. Merge Sorted Array

Original Problem
----------------
You are given two integer arrays nums1 and nums2, sorted in non-decreasing order,
and two integers m and n, representing the number of elements in nums1 and nums2
respectively.

Merge nums1 and nums2 into a single array sorted in non-decreasing order.

The final sorted array should not be returned by the function, but instead be
stored inside the array nums1. To accommodate this, nums1 has a length of
m + n, where the first m elements denote the elements that should be merged,
and the last n elements are set to 0 and should be ignored. nums2 has a length
of n.

Example 1:
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]
Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
The result of the merge is [1,2,2,3,5,6] with the underlined elements coming
from nums1.

Example 2:
Input: nums1 = [1], m = 1, nums2 = [], n = 0
Output: [1]
Explanation: The arrays we are merging are [1] and [].
The result of the merge is [1].

Example 3:
Input: nums1 = [0], m = 0, nums2 = [1], n = 1
Output: [1]
Explanation: The arrays we are merging are [] and [1].
The result of the merge is [1].
Note that because m = 0, there are no elements in nums1. The 0 is only there
to ensure the merge result can fit in nums1.

Constraints:
- nums1.length == m + n
- nums2.length == n
- 0 <= m, n <= 200
- 1 <= m + n <= 200
- -10^9 <= nums1[i], nums2[j] <= 10^9

Follow up:
Can you come up with an algorithm that runs in O(m + n) time?


难度
----
4/10

这题是简单题，但对初学者来说难点在于：不能只想着从前往后插入，而要理解 nums1 后面预留空间的用法。
一旦想通“从后往前放当前最大值”，代码并不长。


中文关键词
----------
non-decreasing:
非递减。可以理解为升序，但允许重复；后一个数不能小于前一个数。

in-place:
原地修改。这里要求不要 return 新数组，而是直接修改 nums1。

constraints:
约束条件。它是题目保证输入一定满足的规则，不是我们需要额外实现的代码。

m:
nums1 前 m 个元素才是有效元素。nums1 的真实长度不是 m，而是 m + n。

n:
nums2 中有效元素的数量，也是 nums1 后面预留空位的数量。


中文逻辑
--------
这道题给了两个已经排好序的数组 nums1 和 nums2，要求把它们合并成一个新的有序数组。
但是题目要求不能 return 一个新数组，而是要直接修改 nums1。

这里最重要的题目设定是：nums1 的长度已经是 m + n。
也就是说，nums1 不是只有 m 个位置，而是已经提前留好了 n 个空位。
nums1 的前 m 个元素才是真正有效、需要参与合并的数字；后面的 n 个 0 只是占位符，要被忽略。
比如 nums1 = [1, 2, 3, 0, 0, 0]，m = 3 时，真正有效的是 [1, 2, 3]，后面的 0 是给 nums2 准备的空间。

如果从前往后合并，问题会变复杂。
因为当 nums2 的某个元素应该插入 nums1 中间时，nums1 后面的有效元素就要整体后移。
这样既麻烦，也容易覆盖还没有处理的数字。
所以这题更适合反过来想：最终数组是升序，小的在前，大的在后；那我们可以先确定最后一个位置应该放谁。

我们使用三个指针：
- i 指向 nums1 有效部分的最后一个元素，也就是 m - 1。
- j 指向 nums2 的最后一个元素，也就是 n - 1。
- k 指向 nums1 整个数组的最后一个位置，也就是 m + n - 1。

因为 nums1 和 nums2 本身都已经是非递减顺序，所以当前还没有处理的最大值，只可能出现在两个数组的末尾：
nums1[i] 或 nums2[j]。
每一轮我们只需要比较这两个值，把更大的那个放到 nums1[k]。

如果 nums1[i] 更大，就把 nums1[i] 放到 nums1[k]，然后 i -= 1。
这表示 nums1 当前这个元素已经被放进最终位置了，下一轮要看 nums1 前一个有效元素。

否则就把 nums2[j] 放到 nums1[k]，然后 j -= 1。
这里的否则包括两种情况：nums2[j] 更大，或者 nums1 的有效元素已经用完。

不管这一轮放的是 nums1[i] 还是 nums2[j]，nums1[k] 这个最终位置都已经确定了。
所以每一轮结束后都要 k -= 1，下一轮继续填更前面的一个位置。

循环条件写 while j >= 0，是因为我们的任务是把 nums2 全部合并进 nums1。
如果 nums2 已经放完了，nums1 剩下的有效元素本来就在前面正确的位置，不需要再动。
如果 nums1 先用完了，循环还会继续把 nums2 剩下的元素放到 nums1 前面。

举例：
nums1 = [1, 2, 3, 0, 0, 0], m = 3
nums2 = [2, 5, 6], n = 3

先比较 3 和 6，把 6 放到最后：
[1, 2, 3, 0, 0, 6]

再比较 3 和 5，把 5 放到倒数第二个位置：
[1, 2, 3, 0, 5, 6]

再比较 3 和 2，把 3 放到倒数第三个位置：
[1, 2, 3, 3, 5, 6]

最后继续处理剩下的 2，结果变成：
[1, 2, 2, 3, 5, 6]

这题的核心不是“把 nums2 直接接到 nums1 后面”，而是利用 nums1 后面的空位，从后往前依次放当前最大的元素。
这样既不会覆盖前面还没处理的有效数字，也能保证最终数组是有序的。


易错点
------
1. 把 m 当成 nums1 的长度。
   m 只是 nums1 前面有效元素的数量；nums1 的真实长度是 m + n。

2. 忘记 nums1 后面的 0 只是占位符。
   这些 0 不是有效数字，不能参与排序比较。

3. 从前往后插入导致覆盖或频繁移动元素。
   这题更适合从后往前填，因为 nums1 后面已经有空位。

4. 循环条件写成 while i >= 0 and j >= 0。
   这样 nums2 剩下的元素可能没有全部放进 nums1。更稳的是 while j >= 0。

5. 每轮放入元素后忘记移动 k。
   不管放的是 nums1[i] 还是 nums2[j]，nums1[k] 都已经确定了，所以 k 必须往前移。


题解代码
--------
"""


class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        i = m - 1
        j = n - 1
        k = m + n - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1

            k -= 1


if __name__ == "__main__":
    nums1 = [1, 2, 3, 0, 0, 0]
    nums2 = [2, 5, 6]
    Solution().merge(nums1, 3, nums2, 3)
    print(nums1)
