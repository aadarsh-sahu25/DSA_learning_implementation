
def max_heapify(arr,index):
    left=2*index+1
    right=2*index+2
    largest=index
    if left<len(arr) and arr[left]>arr[index]:
        largest=left
    if right<len(arr) and arr[right]>arr[largest]:
        largest=right

    if largest!=index:
        arr[largest],arr[index]=arr[index],arr[largest]
        max_heapify(arr,largest)

def build_maxHeap(arr):
    i=(len(arr)-2)//2
    while i>=0:
        max_heapify(arr,i)
        i-=1

def priority_Max_deque(arr):
    if not arr:
        return None
    
    temp=arr[0]
    arr[0]=arr[-1]
    arr.pop()
    if arr:
        max_heapify(arr,0)
    return temp

def peek_heap_maximum(arr):
    if arr:
        return arr[0]
    else:
        return None

def enque_insert(arr,data):
    arr.append(data)
    index=(len(arr)-2)//2
    m=-1
    while index>=0:
        if arr[index]<arr[m]:
            arr[index],arr[m]=arr[m],arr[index]
            m=index
            index=(index-1)//2
        else:
            return

lis=[int(x) for x in input('Enter the numbers present in the queue separated by space:- ').split(' ')]
print('current list:- ',lis)
build_maxHeap(lis)
print('after heapify: ',lis)
print('extracting max. number:- ',priority_Max_deque(lis))
print('after extracting max:- ',lis)
enque_insert(lis,85)
print('max element:- ',peek_heap_maximum(lis))
print('new list:- ',lis)
