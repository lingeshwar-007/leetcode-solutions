-- Last updated: 12/16/2026, 11:40:13 AM
# Write your MySQL query statement below
SELECT p.firstName,p.lastName,a.city,a.state from Person p Left join Address as a on p.personId=a.personId