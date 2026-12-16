# 4134. K-Step Array Simulation

**Difficulty:** Easy  
[View on LeetCode](https://leetcode.com/problems/k-step-array-simulation/)

---

You are given an integer array `nums` of length `n` and an integer `k`.

Initially, `updated` is a copy of `nums`.

In each step, `updated` is modified using `nums`. For each index `i`, independently apply the following rules:

- If `i > 0` and `nums[i] > nums[i - 1]`, increment `updated[i]` by 1.
- If `i < n - 1` and `nums[i] <= nums[i + 1]`, decrement `updated[i]` by 1.

All updates are performed **simultaneously**, using only the values from the current array `nums` to determine the changes.

After computing the `updated` array for the current step, set `nums = updated` for the next step.

Return `nums` after **exactly** `k` steps.

**Example 1:**

**Input:** nums = [3,1,2,4,2], k = 1

**Output:** [3,0,2,5,2]

**Explanation:**

Initially, `updated = nums = [3, 1, 2, 4, 2]`. The Step 1 updates are as follows:

<table style="border: 1px solid black; text-align: center;">
	<tbody>
		<tr>
			<th style="border: 1px solid black;">i</th>
			<th style="border: 1px solid black;">nums[i]</th>
			<th style="border: 1px solid black;">nums[i] &gt; nums[i - 1]</th>
			<th style="border: 1px solid black;">nums[i] &lt;= nums[i + 1]</th>
			<th style="border: 1px solid black;">Change</th>
			<th style="border: 1px solid black;">updated[i]</th>
		</tr>
		<tr>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">No left neighbor</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">3</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">-1</td>
			<td style="border: 1px solid black;">0</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">(+1) + (-1) = 0</td>
			<td style="border: 1px solid black;">2</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">4</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">+1</td>
			<td style="border: 1px solid black;">5</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">4</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">No right neighbor</td>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">2</td>
		</tr>
	</tbody>
</table>

After Step 1, `nums = updated = [3, 0, 2, 5, 2]`. Since `k = 1`, we return `[3, 0, 2, 5, 2]`.

**Example 2:**

**Input:** nums = [1,1,2,2], k = 2

**Output:** [-1,-1,2,2]

**Explanation:**

Initially, `updated = nums = [1, 1, 2, 2]`. The Step 1 updates are as follows:

<table style="border: 1px solid black; text-align: center;">
	<tbody>
		<tr>
			<th style="border: 1px solid black;">i</th>
			<th style="border: 1px solid black;">nums[i]</th>
			<th style="border: 1px solid black;">nums[i] &gt; nums[i - 1]</th>
			<th style="border: 1px solid black;">nums[i] &lt;= nums[i + 1]</th>
			<th style="border: 1px solid black;">Change</th>
			<th style="border: 1px solid black;">updated[i]</th>
		</tr>
		<tr>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">No left neighbor</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">-1</td>
			<td style="border: 1px solid black;">0</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">-1</td>
			<td style="border: 1px solid black;">0</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">(+1) + (-1) = 0</td>
			<td style="border: 1px solid black;">2</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">No right neighbor</td>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">2</td>
		</tr>
	</tbody>
</table>

After Step 1, `nums = updated = [0, 0, 2, 2]`. The Step 2 updates are as follows:

<table style="border: 1px solid black; text-align: center;">
	<tbody>
		<tr>
			<th style="border: 1px solid black;">i</th>
			<th style="border: 1px solid black;">nums[i]</th>
			<th style="border: 1px solid black;">nums[i] &gt; nums[i - 1]</th>
			<th style="border: 1px solid black;">nums[i] &lt;= nums[i + 1]</th>
			<th style="border: 1px solid black;">Change</th>
			<th style="border: 1px solid black;">updated[i]</th>
		</tr>
		<tr>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">No left neighbor</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">-1</td>
			<td style="border: 1px solid black;">-1</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">1</td>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">-1</td>
			<td style="border: 1px solid black;">-1</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">True</td>
			<td style="border: 1px solid black;">(+1) + (-1) = 0</td>
			<td style="border: 1px solid black;">2</td>
		</tr>
		<tr>
			<td style="border: 1px solid black;">3</td>
			<td style="border: 1px solid black;">2</td>
			<td style="border: 1px solid black;">False</td>
			<td style="border: 1px solid black;">No right neighbor</td>
			<td style="border: 1px solid black;">0</td>
			<td style="border: 1px solid black;">2</td>
		</tr>
	</tbody>
</table>

After Step 2, `nums = updated = [-1, -1, 2, 2]`. Since `k = 2`, we return `[-1, -1, 2, 2]`.

**Constraints:**

- `2 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`
