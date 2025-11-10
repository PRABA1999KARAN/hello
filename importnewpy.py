import os
host=input("Enter host to ping:")
response=os.system(f"ping-c 2{host}")
if response==0:
    print("host is reachable")
else:
     print("host is not reachable")
