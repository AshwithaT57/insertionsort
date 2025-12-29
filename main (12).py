class solution:
    def insertionsort(self,arr):
        #code here
        n=len(arr)
        for i in range(1,n):
            key=arr[1]
            j=i-1
            while j>=0 and arr[j]>key:
                arr[j+1]=arr[j]
                j-=i-1
            arr[j+1]=key
        return arr