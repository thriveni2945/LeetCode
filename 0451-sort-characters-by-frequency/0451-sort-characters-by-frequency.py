class Solution:
    def frequencySort(self, s: str) -> str:
        n=len(s)
        hashmap = {}
        for ch in s:
            hashmap[ch] = hashmap.get(ch,0)+1
        buckets = ["" for bucket in range(n+1)]
        for key , val in hashmap.items():
                buckets[val] += key * val
        buckets.reverse()

        return "".join(buckets)