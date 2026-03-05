class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A=sorted(nums1+nums2)
        l=len(A)
        mid=l//2
        if(l%2==0):
            b=(A[mid]+A[mid-1])/2
            return b
        else:
            return A[mid]
