dict={
    "name":"keshav",
    "college":"rggec",
    "cgpa":6.7,
    "maarks":[68,79,66,64,72]
}
#print(dict)
#print(dict["name"])
# dict["name"]="aditya"
# print(dict)
# dict["las name"]= "sharma"
# print(dict)
#nul dictionary
# nulldict={}
# #print(nulldict)
# nulldict["name"]="keshav"
# nulldict["age"]="20.10"
# nulldict["educational instituet"]="rggec","dcs","aibot","gssbschool"
# print(nulldict)
student={
     "name":"keshav",
     "subject":{
         "vlsi":80,
         "mobile communicaion":90,
         "cn":90
    },
     "sem": "6th"
 }
# print(student["subject"]["cn"])
# student["subject"]["maths"]=30
# print(student)

# dictionary_method

"""mydict.keys()
mydict.values()
mydict.items()
mydict.get("keys")
mydict.update(newdict)
"""
# print(student.keys())
# print(list(student.keys()))
# print(len(list(student.keys())))
# print(student.values())
# print(list(student.values()))
# print(len(list(student.values())))
# print(student.items())
# print(list(student.items()))
# print(len(list(student.items())))
# print(student["name"])
# print(student.get("name"))
student.update({"surname":"koundal"})
print(student)
