"""
189. Rotate Array

Original Problem
----------------
Given an integer array nums, rotate the array to the right by k steps, where k
is non-negative.

Example 1:
Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]

Example 2:
Input: nums = [-1,-100,3,99], k = 2
Output: [3,99,-1,-100]
Explanation:
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]

Constraints:
- 1 <= nums.length <= 10^5
- -2^31 <= nums[i] <= 2^31 - 1
- 0 <= k <= 10^5

Follow up:
- Try to come up with as many solutions as you can. There are at least three
  different ways to solve this problem.
- Could you do it in-place with O(1) extra space?


难度
----
5/10

这题本身不难理解：把数组向右移动 k 步。
真正容易卡住的是：如果一步一步模拟，可能超时；如果用三次反转法，又需要理解它其实是在“逻辑切割，但物理上不切数组”。
所以这题评为 5/10。


中文关键词
----------
rotate array:
旋转数组。把数组元素按方向移动，超出边界的元素回到另一端。

to the right:
向右。题目里表示每个元素往右移动位置。

steps:
步数。题目里 k steps 表示移动 k 次。

non-negative:
非负数。表示大于等于 0。

in-place:
原地修改。这里要求直接修改 nums，而不是返回一个新数组。

O(1) extra space:
常数额外空间。表示不能开一个随着数组长度变大的新数组。

at least:
至少。题目里 at least three different ways 表示至少有三种不同解法。


通用关键点：先处理 k
-------------------
数组长度为 n 时，右移 n 次会回到原样。

比如：
nums = [1, 2, 3, 4, 5]

右移 5 次以后还是：
[1, 2, 3, 4, 5]

所以真正有效的移动次数是：
k = k % n

例如 n = 7，k = 10。
右移 10 次和右移 3 次效果一样，因为 10 % 7 = 3。


解法一：一步一步模拟
--------------------
这是最贴近题目解释的方法。
每次右移一步，就是把最后一个元素拿出来，放到数组最前面，其余元素整体往后移动。

例如：
[1,2,3,4,5,6,7]

右移一步：
[7,1,2,3,4,5,6]

再右移一步：
[6,7,1,2,3,4,5]

这个方法适合理解题目，但不适合作为最终提交。
因为如果每一步都移动整个数组，一共移动 k 步，时间复杂度是 O(n * k)。
当 n 和 k 都很大时会超时。


解法一代码：模拟法
------------------
"""


class SolutionSimulation(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n

        for _ in range(k):
            last = nums[-1]
            for i in range(n - 1, 0, -1):
                nums[i] = nums[i - 1]
            nums[0] = last


"""
解法二：切片法
--------------
这是最好理解的一版。

右移 k 位，本质就是把数组切成两段：
A = 前 n-k 个元素
B = 后 k 个元素

原数组是：
A + B

目标是：
B + A

例如：
nums = [1,2,3,4,5,6,7], k = 3

A = [1,2,3,4]
B = [5,6,7]

旋转后就是：
B + A = [5,6,7,1,2,3,4]

代码里要注意：
nums[:] = nums[-k:] + nums[:-k]

必须写 nums[:]，不能写 nums =。
nums = 只是让局部变量指向一个新列表，不会修改 LeetCode 传进来的原数组。
nums[:] = 才是把原数组内容整体替换掉。

复杂度：
时间复杂度 O(n)。
空间复杂度 O(n)，因为切片会创建新列表。


解法二代码：切片法
------------------
"""


class SolutionSlice(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n

        nums[:] = nums[-k:] + nums[:-k]


"""
解法三：三次反转法
------------------
这是 follow-up 想要的 O(1) 额外空间解法。

它的本质仍然是切割：
A = 前 n-k 个元素
B = 后 k 个元素

目标仍然是：
A + B -> B + A

切片法是真的切成 B + A，会创建新数组。
三次反转法是脑子里切，物理上不切数组，通过原地交换完成同样的效果。

步骤：
1. 反转整个数组。
   原来是 A + B。
   整体反转后变成 reverse(B) + reverse(A)。
   这一步的意义是：先把 B 搬到前面，把 A 搬到后面，但两段内部顺序暂时都是反的。

2. 反转前 k 个元素。
   前 k 个元素就是刚刚被搬到前面的 reverse(B)。
   把它反转回来，变成 B。

3. 反转剩下的元素。
   后面的元素是 reverse(A)。
   把它反转回来，变成 A。

最终得到：
B + A

例子：
nums = [1,2,3,4,5,6,7], k = 3

先分成：
A = [1,2,3,4]
B = [5,6,7]

目标是：
[5,6,7,1,2,3,4]

第一步整体反转：
[7,6,5,4,3,2,1]

第二步反转前 3 个：
[5,6,7,4,3,2,1]

第三步反转后面的部分：
[5,6,7,1,2,3,4]

reverse(left, right) 的含义：
把 nums 中下标 left 到 right 这一段原地反转。
left 从左边开始，right 从右边开始。
每次交换 nums[left] 和 nums[right]，然后 left += 1，right -= 1。
当 left >= right 时，说明两边已经走到中间，反转完成。

nums[left], nums[right] = nums[right], nums[left]
是 Python 的交换写法。
它表示把左右两个位置的值互换。
不要把它理解成顺序执行的两句赋值；Python 会先取右边两个值，再一起赋给左边。

复杂度：
时间复杂度 O(n)。
空间复杂度 O(1)。


解法三代码：三次反转法
----------------------
"""


class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n

        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)


"""
易错点
------
1. 忘记 k = k % len(nums)。
   k 可能大于数组长度。右移 n 次等于没动，所以要先取余。

2. 写 nums = nums[-k:] + nums[:-k]。
   这不会修改原数组，只是让局部变量指向新列表。题目要求原地修改，要写 nums[:] = ...

3. 不理解 n - 1 和 k - 1。
   数组下标从 0 开始，所以最后一个下标是 n - 1。
   前 k 个元素的下标是 0 到 k - 1。

4. 三次反转时右指针写成 right += 1。
   反转是从两边往中间走，所以 left += 1，right -= 1。

5. 把三次反转理解成真的切数组。
   它只是逻辑上分成 A 和 B，实际操作是原地交换，不创建新数组。
"""


if __name__ == "__main__":
    expected = [5, 6, 7, 1, 2, 3, 4]

    nums1 = [1, 2, 3, 4, 5, 6, 7]
    SolutionSimulation().rotate(nums1, 3)
    print(nums1)

    nums2 = [1, 2, 3, 4, 5, 6, 7]
    SolutionSlice().rotate(nums2, 3)
    print(nums2)

    nums3 = [1, 2, 3, 4, 5, 6, 7]
    Solution().rotate(nums3, 3)
    print(nums3)

    assert nums1 == expected
    assert nums2 == expected
    assert nums3 == expected
