class productObject():


    def __init__(self,brand,type):
        self.brand = brand
        self.type= type

    def tax_calculator(self,month,price):
        print (f"calculating price for  {price} ")
        print (self.brand) 

        if month ==12:
            final_price = price * 0.8

        elif month ==1 :
            final_price = price * 0.9 

        else:
            print ("price will calculate without discount")

        return final_price