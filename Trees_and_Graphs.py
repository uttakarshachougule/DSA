#Leetcode 144. Binary Tree Preorder Traversal
def preorderTraversal(self, root: TreeNode | None) -> list[int]:
  result=[]
  def dfs(node):
    if node is None:
      return result
    result.append(node.val)
    dfs(node.left)
    dfs(node.right)
  dfs(root)
  return result

#Leetcode 94. Binary Tree Inorder Traversal
def inorderTraversal(self, root: TreeNode | None) -> list[int]:
  result=[]
  def helper(node):
    if node is None:
      return result
    helper(node.left)
    result.append(node.val)
    helper(node.right)
  helper(root)
  return result

#Leetcode 145. Binary Tree Postorder Traversal
def postorderTraversal(self, root: TreeNode | None) -> list[int]:
  result=[]
  def helper(node):
    if node is None:
      return result
    helper(node.left)
    helper(node.right)
    result.append(node.val)
  helper(root)
  return result

#150. Evaluate Reverse Polish Notation
def evalRPN(self, tokens: list[str]) -> int:
  stack = []
  for t in tokens:
    if t in "+-*/" and len(t) == 1:
      b = stack.pop()  # second operand comes off first
      a = stack.pop()
      if t == "+": stack.append(a + b)
      elif t == "-": stack.append(a - b)
      elif t == "*": stack.append(a * b)
      else: stack.append(int(a / b))
    else:
      stack.append(int(t))
  return stack[0]


# Ldeetcode 102. Binary Tree Level Order Traversal
def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        result=[]
        def helper (node,level):
            if node is None:
                return 
            if len(result)==level:
                result.append([])            
            result[level].append(node.val)

            helper(node.left,level +1)
            helper(node.right,level+1)
        helper(root,0)

        return result

#leetcode 104. Maximum Depth of Binary Tree
def maxDepth(self, root: TreeNode | None) -> int:
        def helper(node):
            if node==None:
                return 0
            l=helper(node.left)
            r=helper(node.right)
            t=max(l,r)+1 
            return t                  
        return helper(root)
