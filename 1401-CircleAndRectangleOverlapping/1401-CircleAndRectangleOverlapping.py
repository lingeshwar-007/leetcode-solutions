# Last updated: 12/16/2026, 11:35:57 AM
class Solution:
    def checkOverlap(self, radius, xCenter, yCenter, x1, y1, x2, y2):
        closestX = max(x1, min(xCenter, x2))
        closestY = max(y1, min(yCenter, y2))
        dx = xCenter - closestX
        dy = yCenter - closestY
        return dx * dx + dy * dy <= radius * radius