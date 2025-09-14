menu_libanais = ("hummous","kafta","labné","taboulé")

while True:
    action = input("Choose an action: View, Add, Remove, Update, or Exit ").strip().lower()
   
    if action == "view":
        print("Current menu:")
        for item in menu_libanais:
            print("-", item)
            
    elif action == "add":
        item = input("Enter item to add: ").strip().lower()
        
        if item not in menu_libanais:
           menu_libanais_list = list(menu_libanais)
           menu_libanais_list.append(item)
           menu_libanais = tuple(menu_libanais_list)
           
        else:
            print(item,"is already in the menu")
        
    elif action == "remove":
        item = input("Enter item to remove: ").strip().lower()
        
        if item in menu_libanais:
             menu_libanais_list = list(menu_libanais)
             menu_libanais_list.remove(item)
             menu_libanais = tuple(menu_libanais_list)
             print (item,"has been removed from the menu")
             
        
        elif item not in menu_libanais:
             print(item,"is not on the menu")
             
    elif action == "update":
        old_dish=input("Enter dish to update: ").strip().lower()
        
        if old_dish in menu_libanais:
            new_item= input ("Enter dish item: ").strip().lower()
            menu_libanais_list = list(menu_libanais)
            menu_libanais_list[menu_libanais.index(old_dish)]=new_item
            menu_libanais= tuple(menu_libanais_list)
            print(old_dish,"has been updated to", new_item)
            
        else:
            print(old_dish,"is not in the menu")
            
    elif action == "Exit":
        print("Menu modifications are done")
        break
    
    else:
        ("Invaid action.Please pick a valid action") 
        
            

    
        
             

             
    
             
    
             
        
    
        
