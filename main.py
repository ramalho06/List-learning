class Node:
    def __init__(self,proximo=None, dado=None):
        self.dado=dado
        self.proximo=proximo
        
class linked_list:
    
    def __init__(self,*node):
        self.f_node=node[0]
        self.len=0
        if len(node)>1:
            self.add_node(node)

    def add_node(self, node):
        
        for idx in range(len(node)):
            if idx==len(node)-1:
                node[idx].proximo=self.f_node
            else:
                node[idx].proximo=node[idx+1]
            self.len+=1
                              
    def visual(self,target=None):
        if target==None:
            print(self.f_node.dado)
            actual_node=self.f_node.proximo       
            for _ in range(self.len):
                print(actual_node.dado)
                actual_node=actual_node.proximo
                
            
no1=Node(dado="Davi")
no2=Node(dado="Ana")
no3=Node(dado="Marcelo")

lista=linked_list(no1,no2,no3)

lista.visual()
