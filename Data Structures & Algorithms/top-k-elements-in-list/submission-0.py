class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for n in nums:
            if n in freq:
                freq[n] += 1
            else: 
                freq[n] = 1
        buckets = [[] for _ in range(len(nums)+1)]
        for num,count in freq.items():
            buckets[count].append(num)

        out = []
        for x in range(len(buckets)-1,0, -1):
            if len(out) == k:
                    exit
            else:
                out=out + buckets[x]
 
        return out
        