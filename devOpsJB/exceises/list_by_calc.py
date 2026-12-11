dates = ["10-01-2024","14-02-2024","18-01-2024","08-02-2024","03-09-24","12-01-24"]
result = {
"1":0,
"2":0,
"3":0,
"4":0,
"5":0,
"6":0,
"7":0,
"8":0,  
"9":0,
"10":0,
"11":0,
"12":0


}
for date in dates:
    print (f"Analyzing date {date}")
    splitted = date.split("-")
    month = splitted[1]
    month_as_int = int(month)
    match month_as_int:
        case 1:
            print ("1 found")
            curent_value = result["1"]
            update_value = curent_value + 1
            result["1"] = update_value

        case 2:
            print ("2 found")
            curent_value = result["2"]
            update_value = curent_value + 1
            result["2"] = update_value

        # case 3:
            # adding_to_months_result


    print (f"the result is {result}")
