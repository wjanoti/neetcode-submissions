class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_counter = {}
        for n in nums:
            freq_counter[n] = freq_counter.get(n, 0) + 1
        desc_dict = dict(sorted(freq_counter.items(), key=lambda item: item[1], reverse=True))
        return list(desc_dict.keys())[:k]