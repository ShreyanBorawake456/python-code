class Queue:
    def __init__(self):
        self.event = []
    
    def add_event(self,event):
        self.event.append(event)
        print (f"event added :{event}")

    def process_event(self):
        if len(self.event) == 0:
            print("no events to process")

        else:
            event = self.event.pop(0)
            print("processing event",event)

    def pending_event(self):
        print("pending events are :",self.event)

system = Queue()

while True:
    print("1. Add Event")
    print("2. Process event")
    print("3. Show Pending ")
    print("4. Exite")

    choice = input("Enter your choice :")
    if choice == "1":
        event = input("enter event name:")
        system.add_event(event)

    elif choice == "2":
        system.process_event()

    elif choice == "3":
        system.pending_event()

    elif choice == "4":
        break
    

    else:
        print("invalid choice")
