a = "hi hello ravi garu"
v = ['a', 'e', 'i', 'o', 'u']

consonants = [i for i in a if i.isalpha() and i not in v]
vowels = [i for i in a if i in v]

print( consonants)
print(vowels)