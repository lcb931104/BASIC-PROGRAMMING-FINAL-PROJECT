refrigerator1 = {}
refrigerator2 = {}
refrigerator3 = {}
refrigerator4 = {}
refrigerator5 = {}
refrigerator6 = {}
allday = []
test = 0

while True:
    print("請選擇登記食物或查詢食物 ")
    print("A登記食物 B查詢食物 C結束")
    choice = input("選擇:")

    if choice == "A":
        n1 = 0
        n2 = 0
        n3 = 0

        while True:
            n1 += 1
            n2 += 1
            n3 += 1

            food_register = input("請輸入食品名稱(例如:雞肉便當):")
            store_register = input("請輸入冰箱位置:")
            day_register = int(input("請輸入有效期限(格式範例 20231209):"))
            allday.append(day_register)

            key1 = food_register 
            key2 = store_register 
            key3 = day_register 

            refrigerator1.setdefault(key1, []).append(key2) 
            refrigerator2.setdefault(key1, []).append(key3) 
            refrigerator3.setdefault(key2, []).append(key1) 
            refrigerator4.setdefault(key2, []).append(key3) 
            refrigerator5.setdefault(key3, []).append(key1) 
            refrigerator6.setdefault(key3, []).append(key2) 

            print("請問要繼續登記嗎")
            print("1是 2否")
            cont = input("選擇:")
            if cont == "2":
                break

    elif choice == "B":
        while True:
            print("請選擇食物查詢方式 ")
            print("1食品名稱 2冰箱位置 3有效期限")
            search_type = int(input("選擇:"))

            if search_type == 1:
                search_food = input("請輸入食品名稱(例如:雞肉便當):")
                locations = refrigerator1.get(search_food, [])
                dates = refrigerator2.get(search_food, [])
                print("此食品在", locations)
                print("有效期限分別為", dates)

            elif search_type == 2:
                search_place = input("請輸入冰箱位置:")
                foods_in_fridge = refrigerator3.get(search_place, [])
                dates_in_fridge = refrigerator4.get(search_place, [])
                print("此冰箱中有", foods_in_fridge)
                print("有效期限分別為", dates_in_fridge)

            elif search_type == 3:
                test = 0
                search_day = input("請輸入今日日期(格式範例 20231209):")
                search_day = int(search_day)
                i = 0
                n3 = int(n3)
                while(i < n3):
                    day = int(allday[i])
                    i += 1
                    if(day < search_day):
                        continue

                    foods_by_date = refrigerator5.get(day, [])
                    fridges_by_date = refrigerator6.get(day, [])
                    test = 1
           
           
                    print("有效期限內的食物有", foods_by_date)
                    print("它在", fridges_by_date)
                   
                if (test == 0):
                    print("None")

            print("請問要繼續查詢嗎")
            print("1是 2否")
            cont = input("選擇:")
            if cont == "2":
                break

    elif choice == "C":
        break
