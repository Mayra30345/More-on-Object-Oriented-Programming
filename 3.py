class pair_elements:
    def twosum(self,num,target):
      lookup={}
      for i, num in enumerate(num):
        if target-num in lookup:
            return(lookup[target-num],i)
        lookup[num]=i
value=int(input("Enter value for which you want to make this search:  "))
print(pair_elements().twosum((10,20,30,40,50,60,70),value))