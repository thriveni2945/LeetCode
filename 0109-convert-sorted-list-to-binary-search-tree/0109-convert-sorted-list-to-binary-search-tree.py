class Solution:
    def sortedListToBST(self, head):
        a=[]
        while head:a.append(head.val);head=head.next
        def f(x):
            if not x:return
            m=len(x)//2
            r=TreeNode(x[m])
            r.left=f(x[:m]);r.right=f(x[m+1:])
            return r
        return f(a)