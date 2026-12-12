"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return None
        arr={}
        cur=head
        while cur:
            n=Node(cur.val)
            arr[cur] = n
            cur=cur.next
        cur=head
        while cur:
            nw=arr[cur]
            nw.next=arr[cur.next] if cur.next else None
            nw.random=arr[cur.random] if cur.random else None
            cur=cur.next
        return arr[head]
