class Node:
    def __init__(self,id:int,data,right=None,left=None):
        self.id=id
        self.data=data
        self.right=right
        self.left=left
        

class BinaryTree:
    def __init__(self):
        self.len=0
        self.root=None
        
    def insert_node(self,node):

        if self.len==0:
            self.root=node
            
        else:
            actual_node=self.root
            
            while True:
                
                if node.id>actual_node.id:
                    if actual_node.right==None:
                        actual_node.right=node
                        self.len+=1
                        return True
                    else:
                        actual_node=actual_node.right
                        
                elif node.id<actual_node.id:
                    if actual_node.left==None:
                        actual_node.left=node
                        self.len+=1
                        return True
                    else:
                        actual_node=actual_node.left
                else:
                    return False
    
    def search(self,key):
        actual_node=self.root
        
        while actual_node is not None:
            
            if actual_node.id==key:
                return actual_node
            else:
                if actual_node.id>key:
                    actual_node=actual_node.left
                    
                elif actual_node.id<key:
                    actual_node=actual_node.right
    
        return None
    
    def in_order(self):
        p_nodes=[]
        datas=[]
        actual_node=self.root
        while True:
            if actual_node.left==None:
                pass
    
    