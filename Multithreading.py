import threading
import time

def task(name):
    for i in range(1, 4): 
        print(name, "working:", i)
        time.sleep(0.5)
    
thread1 = threading.Thread(target = task,args = ("Thread1",))
thread2 = threading.Thread(target = task,args = ("Thread2",))
thread1.start()
thread2.start()
thread1.join()
thread2.join()
print("Both threads completed")
