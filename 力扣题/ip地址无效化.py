def defangIPaddr(self, address: str) -> str:
    IP_list = address.split(".")
    return "[.]".join(IP_list)
self = input()
address = input()
print(defangIPaddr(self,address))

def defangIPaddr(self, address: str) -> str:
    return address.replace(".", "[.]")