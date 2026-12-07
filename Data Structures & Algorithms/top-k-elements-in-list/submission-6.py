class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        mp = {}

        for n in nums:
            mp[n] = mp.get(n, 0) + 1


        arr = []

        for num in mp:
            arr.append([-mp[num], num])

        heapq.heapify(arr)

        res = []
        for i in range(k):
            count, num = heapq.heappop(arr)
            res.append(num)

        return res

        