# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        def helper(start,end):
            if start==end:
                return None
            slow=start
            fast=start
            while (fast is not end) and (fast.next is not end):
                slow=slow.next
                fast=fast.next.next
            root=TreeNode(slow.val)
            root.left=helper(start,slow)
            root.right=helper(slow.next,end)
            return root
        root=helper(head,None)
        return root
        