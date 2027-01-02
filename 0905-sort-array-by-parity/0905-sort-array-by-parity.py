class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        l=0
        r=len(nums)-1
        arr1=[]
        arr2=[]
        for i in range(l,r+1):
            if nums[i]%2==0:
                arr1.append(nums[i])
            else:
                arr2.append(nums[i])
        return arr1+arr2


