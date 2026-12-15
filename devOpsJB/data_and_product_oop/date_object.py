from datetime import datetime

class dateObject():

    def __init__(self):
        pass

    def get_month_by_digits(self):
        month_num = datetime.now().month 
        return month_num

    def get_month_by_words (self):
        month_name = datetime.now().strftime("%B")
        return month_name


    