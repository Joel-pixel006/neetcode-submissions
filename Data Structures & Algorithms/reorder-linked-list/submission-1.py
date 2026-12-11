# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return ''
        arr=[]
        cur=head
        while cur:
            arr.append(cur)#- val: The data.- next: Reference to the next node.

            cur=cur.next
        l,r=0,len(arr)-1#used 2pters on last and first 
        while l<r:
            arr[l].next = arr[r]
            l+=1
            if l>=r:
                break
            arr[r].next = arr[l]
            r-=1
        arr[l].next=None
