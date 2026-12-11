items=input().split()
dict={items[i+1]:items[i] for i in range(0,len(items),2)}
print(dict)