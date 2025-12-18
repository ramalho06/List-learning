from random import shuffle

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
        
    def insert_node(self,dados):
        
        node=Node(id=dados["id"],data=dados["data"])

        if self.len==0:
            self.root=node
            self.len+=1
            return True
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
                    print("duplicata")
                    return False
    
    def search(self,key):
        actual_node=self.root
        
        while actual_node is not None:
            
            if actual_node.id==key:
                return actual_node.data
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
        
        while actual_node is not None or len(p_nodes)>0:
            if actual_node==None:
                actual_node=p_nodes.pop()
                datas.append(actual_node.data)
                actual_node=actual_node.right
            else:
                p_nodes.append(actual_node)
                actual_node=actual_node.left
        
        return datas
    
    
    def remove(self,key):
        actual_node=self.root
        p_node=actual_node
        while actual_node is not None:
            
            if actual_node.id==key:

                #Nenhum filho
                if actual_node.left==None and actual_node.right==None:
                    if actual_node==self.root:
                        self.root=None
                        print("Arvore zerada")
                        return True
                    
                    else:                        
                        if p_node.left==actual_node:
                            p_node.left=None
                        else:
                            p_node.right=None
                        return True
                
                #2 filhos(Ainda vou fazer)
                elif actual_node.left!=None and actual_node.right!=None:
                    pass
                
                #1 filho
                else:
                    if p_node.left==actual_node:
                        if actual_node.left!=None:
                            p_node.left=actual_node.left
                        else: 
                            p_node.left=actual_node.right
                            
                    else:
                        if actual_node.right!=None:
                            p_node.right=actual_node.right
                        else:
                            p_node.right=actual_node.left   
                            
            #Percorrendo a arvore
            else:
                p_node=actual_node
                if actual_node.id>key:
                    actual_node=actual_node.left    
                elif actual_node.id<key:
                    actual_node=actual_node.right            
                    
        self.len-=1
        return None
    
    

nomes = ["davi", "ana", "bruno", "caio", "elena", "fabio", "gisele", "heitor", "iris", "joao", "karla"]
nos = [{"id": i, "data": nome} for i, nome in enumerate(nomes, start=10)]
shuffle(nos)
arvore=BinaryTree()

for item in nos:
    arvore.insert_node(dados=item)
    
print(arvore.in_order())


