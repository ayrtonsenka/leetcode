# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        node1 = l1
        node2 = l2
        lista1 = []
        lista2 = []
        while node1:
            lista1.append(node1.val)
            node1 = node1.next

        while node2:
            lista2.append(node2.val)
            node2 = node2.next
        lista1.reverse()
        lista2.reverse()

        n1 = int("".join(map(str, lista1)))
        n2 = int("".join(map(str, lista2)))
        final = []
        for i in (str(n1+n2)):
            final.append(int(i))
        
        final.reverse()
          # ovo već imaš

        dummy = ListNode(0)
        tail = dummy
        for c in final:
            tail.next = ListNode(c)   # napravi čvor sa cifrom
            tail = tail.next          # pomeri se na njega
        return dummy.next