# # """set is the collection of unordered items
# # each element inthe set is unique and immutable
# # we cant store the value of list and dictionary in the set


# # numbers={1, 2,3,3,4,5,6,4,4}
# # print(numbers)
# # print(type(numbers))


# #null_set
# numbs= set()
# # print(type(numbs))  

# #sets method
# # .add(elemts)
# #.remove(ele)
# #.clear()
# #.pop()

# numbs.add(4)
# numbs.add(2.32)
# numbs.add("himanshu")
# numbs.add(2)      
# numbs.add(3)
# numbs.remove("himanshu")
# numbs.clear()
# # for_pop={"helo","bye",1,2,3,4}
# # print(for_pop.pop())
# print(numbs)
   
set={1,2,3,3,4,5,4,5,6}
set2={4,5,6,7,8,9}
print(set.union(set2))
print(set.intersection(set2))

