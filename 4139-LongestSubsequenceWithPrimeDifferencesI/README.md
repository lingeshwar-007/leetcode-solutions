# 4139. Longest Subsequence With Prime Differences I

**Difficulty:** Easy  
[View on LeetCode](https://leetcode.com/problems/longest-subsequence-with-prime-differences-i/)

---

You are given an integer array `nums`.

A **subsequence** of `nums` is called **good** if the difference between the **indices** of every pair of **adjacent** elements in the subsequence is a **prime number**.

In other words, if a subsequence is `[nums[i_1], nums[i_2], ..., nums[i_k]]`, where `i_1 < i_2 < ... < i_k`, then `i_j - i_j-1` must be prime for every `2 <= j <= k`.

A subsequence consisting of a single element is always considered good.

Return the length of the **longest good subsequence** of `nums`.

**Example 1:**

**Input:** nums = [5,20,11]

**Output:** 2

**Explanation:**

- One of the longest good subsequences of `nums` is `[5, 11]`.
- The selected elements are at indices 0 and 2.
- The difference between their indices is `2 - 0 = 2`, which is prime.
- Thus, the answer is 2.

**Example 2:**

**Input:** nums = [12,5,10,13,15,6]

**Output:** 3

**Explanation:**

- One of the longest good subsequences of `nums` is `[12, 13, 6]`.
- The selected elements are at indices 0, 3, and 5.
- The differences between adjacent indices are `3 - 0 = 3` and `5 - 3 = 2`, both of which are prime.
- Thus, the answer is 3.

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
