

# Exercise 1
Queue = [-1, -1, -1, -1, -1]
HeadPointer = -1
TailPointer = -1
NumberItems = 0

def IsEmpty():
    return NumberItems == 0


def IsFull():
    return NumberItems == 5


# Exercise 2
def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    
    if IsFull():
        return False
    
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
            
    Queue[TailPointer] = Data
    NumberItems += 1
    return True

Queue[TailPointer] = Data
    NumberItems += 1
    return True

# Exercise 3
def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    
    if IsEmpty():
        return -1
    item = Queue[HeadPointer]
    
    HeadPointer += 1
    if HeadPointer == 5:
        HeadPointer = 0
        
    NumberItems -= 1
    
    if IsEmpty():
        HeadPointer = -1
        TailPointer = -1
        
    return item


# Exercise 4
def Peek():
    global Queue, HeadPointer, NumberItems
    if IsEmpty():
        return -1
    return Queue[HeadPointer]

items = []
    current = HeadPointer
    for _ in range(NumberItems):
        items.append(str(Queue[current]))
        current += 1
        if current == 5:
            current = 0
            
    return " ".join(items)
def ShowQueue():
    global Queue, HeadPointer, NumberItems
    if IsEmpty():
        return ""

# Exercise 5
def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    
    Queue = [-1, -1, -1, -1, -1]
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0

    for song in Songs:
        Enqueue(song)
        
    played_songs = []
    
    for _ in range(Plays):
        song = Dequeue()
        if song == -1:
            break
        played_songs.append(song)
        Enqueue(song)
        
    return played_songs

