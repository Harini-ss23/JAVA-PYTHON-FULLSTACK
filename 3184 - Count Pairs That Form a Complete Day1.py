class Solution(object):
    def countCompleteDayPairs(self, hours):
       
        count = [0] * 24
        ans = 0

        for hour in hours:
            rem = hour % 24

            if rem == 0:
                ans += count[0]
            else:
                ans += count[24 - rem]

            count[rem] += 1

        return ans