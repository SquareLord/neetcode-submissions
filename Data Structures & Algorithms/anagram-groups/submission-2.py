class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            freqtable = [0] * 26
            for c in s:
                freqtable[ord(c) - ord('a')] += 1
            key = tuple(freqtable)
            if key in d:
                d[key].append(s)
            else:
                d[key] = [s]
        return list(d.values())
        
        
        