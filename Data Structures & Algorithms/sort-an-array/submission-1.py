class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def mergeSort(nums, l, r):
            if l==r:
                return nums
            mid= (l+r)//2
            mergeSort(nums , l , mid)
            mergeSort(nums , mid+1 , r)
            merge(nums, l, mid, r)
            return nums

        def merge(nums, l, m, r):
            left, right = nums[l:m+1] , nums[m+1:r+1]
            i , li , ri = l , 0,0
            while li<len(left) and ri<len(right):
                if left[li]<=right[ri]:
                    nums[i]=left[li]
                    li+=1
                else:
                    nums[i]=right[ri]
                    ri+=1
                i+=1
            while li<len(left):
                nums[i]= left[li]
                i+=1
                li+=1
            while ri<len(right):
                nums[i]= right[ri]
                ri+=1
                i+=1
            


        



        return mergeSort(nums, 0, len(nums)-1)