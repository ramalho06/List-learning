class Node:
    def __init__(self,id:int,data,next=None,prev=None):
        self.id=id
        self.data=data
        self.next=next
        self.prev=prev

class BinaryList():
    def __init__(self):
        self.f_node=None
        self.l_node=None
        self.len=0
    
    def add_node(self,node):
        if self.len==0:
            self.f_node=node
            self.l_node=node
        else:
            self.l_node.next=node
            node.prev=self.l_node
            self.l_node=node
            
        self.len+=1
              
    def visual(self):
        actual_node=self.f_node
        while actual_node is not None:
            print(actual_node.data)
            actual_node=actual_node.next
    
    def update(self,target,new_data):
        actual_node=self.f_node
        while actual_node is not None:
            if actual_node.id==target:
                actual_node.data=new_data
                print(f"ID({target}) Atualizado!")
                return 1
            actual_node=actual_node.next
        print(f"ID({target}) não encontrado")
        return 0

    def remove(self,target):
        if self.len>0:
            actual_node=self.f_node
            
            while actual_node is not None:
                if actual_node.id==target:
                    found_node=actual_node
                    break
                actual_node=actual_node.next
            
            #Único Nó
            if found_node==self.f_node and found_node==self.l_node:
                self.f_node=None
                self.l_node=None
            
            #Primeiro nó
            elif found_node==self.f_node:
                self.f_node=self.f_node.next
                self.f_node.prev=None
            
            #Ultimo nó
            elif found_node==self.l_node:
                self.l_node=self.l_node.prev
                self.l_node.next=None
                
            #Outros
            else:
                found_node.prev.next=found_node.next
                found_node.next.prev=found_node.prev
            self.len-=1
        else:
            print("Não há elementos na lista")


no1=Node(id=10,data="Davi")
no2=Node(id=20,data="Ana")
no3=Node(id=99,data="Marcelo")
no4=Node(id=67,data="Pedro")
no5=Node(id=271,data="Gustavo")

bi_list=BinaryList()

dados=[no1,no2,no3,no4,no5]


for item in dados:
    bi_list.add_node(item)

bi_list.remove(target=20)
bi_list.visual()
    




    

    
        