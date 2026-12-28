# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        temp=head
        data=None
        prev=None
        while temp:
            i=0
            temp2=temp.next
            while temp2 and temp2.val==temp.val:
                temp2=temp2.next
                i+=1
            if i==0:
                prev=temp
                
            else:
                if temp==head:
                    head=temp2
                else:
                    prev.next=temp2
                    
            temp=temp2
        return head

            
            
            
                

        
            
