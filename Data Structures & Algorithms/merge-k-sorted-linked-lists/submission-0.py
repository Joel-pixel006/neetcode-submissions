# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        nodes=[]
        for lst in lists:
            while lst:
                nodes.append(lst.val)
                lst=lst.next
        nodes.sort()
        D=ListNode()
        cur=D
        for n in nodes:
            cur.next = ListNode(n)
            cur=cur.next
        return D.next
        