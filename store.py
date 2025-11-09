"""customExecption"""
class OutOfStockError(Exception):
   def __init__(self,av_quntity,message="product is out of store"):
      super().__init__(message)
      self.av_quntity = av_quntity
class Store:
    def __init__(self,name):
        self.name = name
        self.product ={}
    def add_product(self,name,quntity):
        for name in self.product:
            self.product[name]=quntity  
    def purchase(self,name,quntity):
        if name in self.product:
           
           if self.product[name]>=quntity:
            self.product[name]-=quntity
        else:
           raise OutOfStockError(self.product[name], f"not enough stock of {name}")
        
store =Store('ITstore')
store.add_product("mouse",20)
store.add_product('keyboard',30)
store.add_product('labtop',25)
try:
   store.purchase("mouse",22)
except OutOfStockError as e:
   print( f"Error: {e}")
   print(f"avaiable quantity:{e.av_quntity}")
