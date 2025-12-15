class Node:
    def __init__(self,id:int,next=None, data=None):
        self.id=id
        self.data=data
        self.next=next
        
class linked_list:
    
    def __init__(self):
        self.f_node=None
        self.l_node=None
        self.len=0
    def add_node(self, node):
        if self.len==0:
            self.f_node=node
            self.l_node=node
        else:
            self.l_node.next=node
            self.l_node=node
        self.len+=1
                 
    def visual(self,target=None):
        if self.len==0:
            return "Lista vazia"
        visited=""
        actual_node=self.f_node
        if target is not None:
            while actual_node is not None:
                if actual_node.id==target:
                    return actual_node.data
                actual_node=actual_node.next
            return f"ID({target}) não encontrado"
        else:
            if actual_node.next==None:
                return actual_node.data
            while actual_node is not None:
                visited+=f"{actual_node.data}, "
                actual_node=actual_node.next
                
            return visited
        
    def update(self,target,new_data):
        actual_node=self.f_node
        while actual_node is not None:
            if actual_node.id==target:
                actual_node.data=new_data
                print(f"ID({target}) Atualizado!")
                return 1
            actual_node=actual_node.next
        print(f"ID({target}) não encontrado")
        return -1
    
    def remove(self,target):
        previus_node=None
        current_node=self.f_node
        found_node=None
        
        while current_node is not None:
            if current_node.id==target:
                found_node=current_node
                break
            previus_node=current_node
            current_node=current_node.next
            
        
        if found_node==None:
            print(f"Nó não encontrado!")
            return 0        
        
        #Primeiro Nó
        elif found_node==self.f_node and found_node==self.l_node:
            self.f_node=None
            self.l_node=None
        elif found_node==self.f_node:
            self.f_node=self.f_node.next
            
        
        else:
            #Ultimo Nó
            if found_node==self.l_node:
                previus_node.next=None
                self.l_node=previus_node
            else:
                previus_node.next=found_node.next
                
        self.len-=1
                    
no1=Node(id=10,data="Davi")
no2=Node(id=20,data="Ana")
# no3=Node(id=99,data="Marcelo")
# no4=Node(id=67,data="Pedro")
# noTeste=Node(id=271,data="Gustavo")
# dados=[no1,no2,no3,no4,noTeste]
dados=[no1,no2]
lista=linked_list()
for item in dados:
    lista.add_node(item)
    
print(lista.visual())
lista.remove(10)
lista.remove(20)
print(lista.visual())





