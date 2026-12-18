class MapSum:

    def __init__(self):
        self.dic={}

    def insert(self, key: str, val: int) -> None:
        self.dic[key]=val

    def sum(self, prefix: str) -> int:
        
        return sum(v for k,v in self.dic.items() if k.startswith(prefix))
            

        


# Your MapSum object will be instantiated and called as such:
# obj = MapSum()
# obj.insert(key,val)
# param_2 = obj.sum(prefix)
