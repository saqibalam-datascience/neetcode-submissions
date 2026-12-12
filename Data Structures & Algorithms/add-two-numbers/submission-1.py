class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l1head = l1
        l2head = l2
        dummy = ListNode(0)
        new = dummy
        rem = 0

        while l1head or l2head or rem:
            # Safely extract values (use 0 if that list has already ended)
            v1 = l1head.val if l1head else 0
            v2 = l2head.val if l2head else 0

            summ = v1 + v2 + rem
            rem = summ // 10
            summ = summ % 10
            new.next = ListNode(summ)

            # Safely advance pointers only if they aren't None
            if l1head:
                l1head = l1head.next
            if l2head:
                l2head = l2head.next
            new = new.next

        return dummy.next
