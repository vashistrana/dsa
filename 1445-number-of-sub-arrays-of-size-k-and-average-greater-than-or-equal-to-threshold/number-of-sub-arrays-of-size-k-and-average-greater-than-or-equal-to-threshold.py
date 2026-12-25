class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        n = len(arr)
        if n <k:
            return 0 

        low = 0
        window = sum(arr[:k])
        count = 1 if (window/k) >= threshold else 0 

        for high in range (k,n):
            window = window + arr[high]-arr[low]
            low += 1
            if (window /k ) >= threshold:
                count+= 1
        return count


