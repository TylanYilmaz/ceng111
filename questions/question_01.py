# CENG111 - Question 01
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def taylor(lst):
    lst.append("west")
    lst=["anti","hero"]
    return lst
my_list=["kanye"]

print(my_list,end="/") 
print(taylor(my_list),end="/") 
print(my_list)

# A) ['kanye', 'west']/['anti', 'hero']/['kanye', 'west']
# B) ['kanye']/['anti', 'hero']/['kanye', 'west']
# C) ['kanye']/['anti', 'hero']/['anti', 'hero']
# D) ['kanye']/['kanye', 'west']/['kanye', 'west']
# E) None of these
