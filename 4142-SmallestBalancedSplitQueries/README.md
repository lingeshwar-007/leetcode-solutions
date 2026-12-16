# 4142. Smallest Balanced Split Queries

**Difficulty:** Hard  
[View on LeetCode](https://leetcode.com/problems/smallest-balanced-split-queries/)

---

You are given a string `s` of length `n` consisting of lowercase English letters, and an array of strings `queries`, where `queries[j] = "c_jd_j"` is a string of two characters with `c_j <= d_j`.

For a query `queries[j]`, only letters that fall in the range from `c_j` to `d_j` **inclusive** are counted. Every other letter of `s` is **ignored**.

An index `i`, where `0 <= i < n - 1`, is a **balanced split** for that query if the number of **distinct** letters in the substring `s[0..i]` **equals** the number of **distinct** letters in the substring `s[i + 1..n - 1]`.

Return an integer array `ans`, where `ans[j]` is the **smallest** balanced split for `queries[j]`, or -1 if none exists.

**Example 1:**

**Input:** s = "abcba", queries = ["ac","aa","bb","yz"]

**Output:** [-1,0,1,0]

**Explanation:**

Ignored letters are shown as `_`.

<table border="1" bordercolor="#ccc" cellpadding="5" cellspacing="0" style="border-collapse:collapse;">
	<thead>
		<tr>
			<th scope="col" style="text-align:center;">Query</th>
			<th scope="col" style="text-align:center;">i</th>
			<th scope="col" style="text-align:center;">s[0..i]</th>
			<th scope="col" style="text-align:center;">Left count</th>
			<th scope="col" style="text-align:center;">s[i + 1..n - 1]</th>
			<th scope="col" style="text-align:center;">Right count</th>
			<th scope="col" style="text-align:center;">Answer</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td rowspan="4" style="text-align:center;">&quot;ac&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;a&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;bcba&quot;</td>
			<td style="text-align:center;">3</td>
			<td rowspan="4" style="text-align:center;">-1</td>
		</tr>
		<tr>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;ab&quot;</td>
			<td style="text-align:center;">2</td>
			<td style="text-align:center;">&quot;cba&quot;</td>
			<td style="text-align:center;">3</td>
		</tr>
		<tr>
			<td style="text-align:center;">2</td>
			<td style="text-align:center;">&quot;abc&quot;</td>
			<td style="text-align:center;">3</td>
			<td style="text-align:center;">&quot;ba&quot;</td>
			<td style="text-align:center;">2</td>
		</tr>
		<tr>
			<td style="text-align:center;">3</td>
			<td style="text-align:center;">&quot;abcb&quot;</td>
			<td style="text-align:center;">3</td>
			<td style="text-align:center;">&quot;a&quot;</td>
			<td style="text-align:center;">1</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;aa&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;a&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;___a&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">0</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;bb&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;_b&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;_b_&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">1</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;yz&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;_&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;____&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">0</td>
		</tr>
	</tbody>
</table>

Thus, `ans = [-1, 0, 1, 0]`.

**Example 2:**

**Input:** s = "aabbc", queries = ["ac","ab","cc","dz"]

**Output:** [2,1,-1,0]

**Explanation:**

<table border="1" bordercolor="#ccc" cellpadding="5" cellspacing="0" style="border-collapse:collapse;">
	<thead>
		<tr>
			<th scope="col" style="text-align:center;">Query</th>
			<th scope="col" style="text-align:center;">i</th>
			<th scope="col" style="text-align:center;">s[0..i]</th>
			<th scope="col" style="text-align:center;">Left count</th>
			<th scope="col" style="text-align:center;">s[i + 1..n - 1]</th>
			<th scope="col" style="text-align:center;">Right count</th>
			<th scope="col" style="text-align:center;">Answer</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td style="text-align:center;">&quot;ac&quot;</td>
			<td style="text-align:center;">2</td>
			<td style="text-align:center;">&quot;aab&quot;</td>
			<td style="text-align:center;">2</td>
			<td style="text-align:center;">&quot;bc&quot;</td>
			<td style="text-align:center;">2</td>
			<td style="text-align:center;">2</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;ab&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;aa&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;bb_&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">1</td>
		</tr>
		<tr>
			<td rowspan="4" style="text-align:center;">&quot;cc&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;_&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;___c&quot;</td>
			<td style="text-align:center;">1</td>
			<td rowspan="4" style="text-align:center;">-1</td>
		</tr>
		<tr>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;__&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;__c&quot;</td>
			<td style="text-align:center;">1</td>
		</tr>
		<tr>
			<td style="text-align:center;">2</td>
			<td style="text-align:center;">&quot;___&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;_c&quot;</td>
			<td style="text-align:center;">1</td>
		</tr>
		<tr>
			<td style="text-align:center;">3</td>
			<td style="text-align:center;">&quot;____&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;c&quot;</td>
			<td style="text-align:center;">1</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;dz&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;_&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;____&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">0</td>
		</tr>
	</tbody>
</table>

Thus, `ans = [2, 1, -1, 0]`.

**Example 3:**

**Input:** s = "ab", queries = ["ab","aa","yz"]

**Output:** [0,-1,0]

**Explanation:**

<table border="1" bordercolor="#ccc" cellpadding="5" cellspacing="0" style="border-collapse:collapse;">
	<thead>
		<tr>
			<th scope="col" style="text-align:center;">Query</th>
			<th scope="col" style="text-align:center;">i</th>
			<th scope="col" style="text-align:center;">s[0..i]</th>
			<th scope="col" style="text-align:center;">Left count</th>
			<th scope="col" style="text-align:center;">s[i + 1..n - 1]</th>
			<th scope="col" style="text-align:center;">Right count</th>
			<th scope="col" style="text-align:center;">Answer</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td style="text-align:center;">&quot;ab&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;a&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;b&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">0</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;aa&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;a&quot;</td>
			<td style="text-align:center;">1</td>
			<td style="text-align:center;">&quot;_&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">-1</td>
		</tr>
		<tr>
			<td style="text-align:center;">&quot;yz&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;_&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">&quot;_&quot;</td>
			<td style="text-align:center;">0</td>
			<td style="text-align:center;">0</td>
		</tr>
	</tbody>
</table>

Thus, `ans = [0, -1, 0]`.

**Constraints:**

- `2 <= n == s.length <= 10^5`
- `s` consists of lowercase English letters.
- `1 <= queries.length <= 10^5`
- `queries[j].length == 2`
- `queries[j]` consists of lowercase English letters.
- `queries[j][0] <= queries[j][1]`
