def highest_even(my_list):
    even = []
    for items in my_list:
        if items%2==0 :
            even.append(items)
    
    if not even:
        return None
    
    maxi = even[0]
    for num in even:
        if num >= maxi:
            maxi = num
        else:
            continue

    return maxi
  
     
print(highest_even([10,2,3,4,5,6,7,8,9]))