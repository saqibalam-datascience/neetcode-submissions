class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow = dummy
        fast = dummy

        # Advance fast n + 1 steps so slow stops right before the target node
        for _ in range(n + 1):
            fast = fast.next

        # Move both pointers together until fast runs past the tail
        while fast:
            slow = slow.next
            fast = fast.next

        # Remove the nth node from the end
        slow.next = slow.next.next

        return dummy.next
