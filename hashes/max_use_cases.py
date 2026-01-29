a,b,c=8,16,10
# We can use it with normal values also.
print(max(a,b,c))
# it can also compare floating point values.
print(max(10.555, 10.55))

#we can get max of list.
print(max([10,16,24,22]))

#### Strings comparision
# going to return string in lexigraphical order
print(max("guruBrahma", "athma", "parambrahma"))
# Finding the Maximum of 3 String Variables According to the Length
print(max("guruBrahma", "athma", "manodairyam", key=len))

# max with dictionaries
square = {2: 4, -3: 9, -1: 1, -2: 4}
print(max(square)) # returns max key
print(max(square, key=lambda k: square[k])) # going to return key with highest value

prices = {
    "banana": 1.20,
    "pineapple": 0.89,
    "apple": 1.57,
    "grape": 2.45,
 }
print(max(prices)) # returns key based on lexigraphical order
print(max(prices, key=lambda key: prices[key]))
print(max(prices.items(), key=lambda item: item[1]))
students = [{'name': 'Alice', 'score': 90}, {'name': 'Bob', 'score': 92}, {'name': 'Charlie', 'score': 88}]
print(max(students, key= lambda std_hsh: std_hsh['score']))
words = ["apple", "banana", "kiwi", "pineapple"]
print( max(words, key=min))