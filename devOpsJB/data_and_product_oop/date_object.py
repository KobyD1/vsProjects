from datetime import datetime

class dateObject():

    def __init__(self):
        self.demo = "abc" 

    def get_month_by_digits(self):
        month_num = datetime.now().month 
        self.month_num= month_num
        return month_num

    def get_month_by_words (self):
        month_name = datetime.now().strftime("%B")
        self.month 
        return month_name


    