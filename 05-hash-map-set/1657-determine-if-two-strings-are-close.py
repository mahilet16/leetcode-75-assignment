class Solution(object):
    def closeStrings(self, word1, word2):
        if len(word1) != len(word2):
            return False

        word1_frq = {}
        word2_frq = {}

        for i in range(len(word1)):
            if word1[i] not in word1_frq:
                word1_frq[word1[i]] = 0
            word1_frq[word1[i]] += 1

            if word2[i] not in word2_frq:
                word2_frq[word2[i]] = 0
            word2_frq[word2[i]] += 1

        if set(word1_frq) != set(word2_frq):
            return False

        return sorted(word1_frq.values()) == sorted(word2_frq.values())