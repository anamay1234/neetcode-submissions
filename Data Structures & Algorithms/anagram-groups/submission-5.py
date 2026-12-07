class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = []
        mp = defaultdict(list)

        for s in strs:

            arr = [0] * 26

            for c in s:
                arr[ord(c) - ord('a')] += 1

            arr = tuple(arr)

            mp[arr].append(s)

        return list(mp.values())
                
        