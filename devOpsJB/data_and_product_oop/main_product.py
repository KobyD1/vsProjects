

from date_object import dateObject
from product_object import productObject


date = dateObject()
product_1 = productObject("Nike","Shoes")
product_2 = productObject("adidas","shirt")
month_by_digit = date.get_month_by_digits()

price_1 = product_1.tax_calculator(month_by_digit,45)
price_2 = product_2.tax_calculator(month_by_digit,34)
price_3 = product_2.tax_calculator(1,66)



print ("code end ")