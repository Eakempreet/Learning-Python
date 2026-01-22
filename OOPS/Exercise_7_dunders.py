class SuperList(list):  # inheretited the List class
    def __len__(self):
        return 1000


super_list1 = SuperList()

print(len(super_list1))    # 1000
super_list1.append(5)
print(super_list1[0])
print(super_list1[:])


print(issubclass(SuperList, list))
