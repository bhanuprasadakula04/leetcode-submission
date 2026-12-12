class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        arr=[]
        seen1={}
        seen2={}
        for i in nums1:
            seen1[i]=seen1.get(i,0)+1
        for j in nums2:
            seen2[j]=seen2.get(j,0)+1
        cnt1=0
        for i in nums1:
            if i in nums2:
                cnt1+=1
        arr.append(cnt1)
        cnt2=0
        for j in nums2:
            if j in nums1:
                cnt2+=1
        arr.append(cnt2)
        return [cnt1,cnt2]
        