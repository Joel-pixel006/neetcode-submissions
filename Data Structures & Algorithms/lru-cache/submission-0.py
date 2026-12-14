
class DoublyNode:
    def __init__(self,val=-1,next=None,prev=None,key=-1):
        self.val=val
        self.next=next
        self.prev=prev
        self.key=key


class LRUCache:

    def __init__(self, capacity: int):
        self.fake_head=DoublyNode()
        self.fake_tail=DoublyNode()

        self.fake_head.next=self.fake_tail
        self.fake_tail.prev=self.fake_head

        self.map={}
        self.capacity=capacity

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        else:
            nw=self.map[key]

            if self.fake_head.next == nw:
                return nw.val

            else:
                l=nw.prev
                r=nw.next

                l.next=r
                r.prev=l

                old_front=self.fake_head.next
                self.fake_head.next=nw
                nw.prev=self.fake_head
                nw.next=old_front
                old_front.prev=nw

                return nw.val

    def put(self, key: int, value: int) -> None:

        if key not in self.map:
            nw=DoublyNode(value,key=key)

            old_front=self.fake_head.next
            self.fake_head.next=nw
            nw.prev=self.fake_head
            nw.next=old_front
            old_front.prev=nw

            self.map[key]=nw

            if len(self.map) > self.capacity:
                old_tail=self.fake_tail.prev

                self.fake_tail.prev=old_tail.prev
                old_tail.prev.next=self.fake_tail

                del self.map[old_tail.key]

        else:
            node=self.map[key]
            node.val=value

            if self.fake_head.next == node:
                return

            l=node.prev
            r=node.next

            l.next=r
            r.prev=l

            old_front=self.fake_head.next
            self.fake_head.next=node
            node.prev=self.fake_head
            node.next=old_front
            old_front.prev=node
