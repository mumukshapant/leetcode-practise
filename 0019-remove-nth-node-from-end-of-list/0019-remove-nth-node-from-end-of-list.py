# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        # removing the head
        # removing the last 
        # removing from middle 

        curr= head 
        length=0 
        while curr!=None: 
            curr=curr.next
            length+=1
        
        #head 
        if length==n : 
            return head.next

        curr=head 
        pos = length-n-1 # pos ka next to be deleted ; 3
        


        while pos>0: 
            curr=curr.next 
            pos-=1 
        curr.next = curr.next.next
        return head 


