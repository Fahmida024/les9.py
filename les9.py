#enqueue is a operation of a que, adding a element to the end of the que
#dequeue removing a element from the front of the que
#ismepty, checking if the que is empty
#isfull, checking if the que is full
#peek, checking the first item in the que
#display, will display the whole que


class Que():
    def __init__(self,n):
        self.list=[]
        self.length=n

    def enque(self,item):
        if len(self.list)<=self.length-1:
            self.list.append(item)
        else:
            print('que is already full')


    def deque(self):
        if len(self.list)==0:
            print("que is empty, can't deque")
        else:
            self.list.pop(0)


    def isempty(self):
        if len(self.list)==0:
            print('que is empty')
        else:
            print('que is not empty')

    def isfull(self):
        if len(self.list)==self.length:
            print('que is full')
        else:
            print('que is not full')

    def peek(self):
        if len(self.list)==0:
            print('list is empty')
        else:
            print(self.list[0])

    def display(self):
        print(self.list)
    
que1=Que(5)
que1.enque(3)
que1.enque(6)
que1.enque(8)
que1.enque(9)
que1.enque(15)
que1.enque(1)
que1.display()
que1.isfull()
que1.deque()
que1.deque()
que1.deque()
que1.deque()
que1.deque()
que1.deque()
que1.display()
