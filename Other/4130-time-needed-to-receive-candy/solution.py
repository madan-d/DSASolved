class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        numChildren+=1
        
        while numChildren!=0:
            candies = 12
            if numAdults>=4:
                candies-=4
                numAdults-=4
            elif numAdults>0:
                candies-=numAdults
                numAdults = 0

            if numChildren>=candies:
                numChildren-=candies    
                candies=0
            else:
                candies-=numChildren
                numChildren = 0

            if numChildren==0:
                return time
            time+=5

        return time
