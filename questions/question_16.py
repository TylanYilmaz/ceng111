# CENG111 - Question 16
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

a=["kratos","atreus",["freya","odin","baldur"]]
b=a[:]
a[2].append("heimdal")
a.append("jormungandr")
a[1]="loki"

print(a,end=" - ") 
print(b)

# A) ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal']]
# B) ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'atreus', ['freya', 'odin', 'baldur']]
# C) ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'atreus', ['freya', 'odin', 'baldur', 'heimdal']]
# D) ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr']
# E) ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal', 'jormungandr'] - ['kratos', 'loki', ['freya', 'odin', 'baldur'], 'jormungandr']
