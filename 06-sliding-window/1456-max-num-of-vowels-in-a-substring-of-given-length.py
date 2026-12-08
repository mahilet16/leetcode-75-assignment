class Solution(object):
    def maxVowels(self, s, k):
        max_count = 0
        vowels = "aeiouAEIOU"

        for i in range(k):
            if s[i] in vowels:
                max_count += 1

        count = max_count

        for i in range(k, len(s)):
            if s[i-k] in vowels:
                count -= 1

            if s[i] in vowels:
                count += 1

            if count > max_count:
                max_count = count

        return max_count

solution=Solution()
print(solution.maxVowels("abciiidef",3))