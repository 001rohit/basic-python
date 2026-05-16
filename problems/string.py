# def count_vowels(text):
#     vowels = "aeiouAEIOU"
#     count = 0

#     for char in text:
#         if char in vowels:
#             count+=1

#     return count

# string = input("Enter a string: ")
# print(f"{string} Number of  vowels in string : ",count_vowels(string))

# def count_consonants(text):
#     vowels = "aeiouAEIOU"
    # count=0

    # for char in text:
    #     if char.isalpha() and char not in vowels:
    #         count+=1
    # return count

# string = input("Enter a string: ")
# print("Number of consonent",count_consonants(string))

# reverse string

# string1 = input("Enter any string value: ")

# print(string1[::-1])

# check palindronme string
# string2 = input("enter any value in string: ")
# reverse = string2[::-1]

# if(string2==reverse):
#     print("pallindrom")
# else:
#     print("Not Pallindrom")

# count words in a string
# def count_words(text):
#     count=0
#     for val in range(len(text)):
#         count+=1
#     print(count)

# name = "rohit"
# count_words(name)

# def convert_upper(text):
#     upper1= text.upper()
#     print(upper1)

# name ="rohit"
# convert_upper(name)

# count digit , letter ,special character 

# text = input("Enter a string: ")
# digits = 0
# letters = 0
# special =0

# for char in text:
#         if char.isdigit():
#              digits+=1
#         elif char.isalpha():
#              letters+=1
#         else:
#              special+=1

# print("Letters: ",letters)
# print("Digits: ",digits)
# print("special characters: ",special)



# text = input("Enter a string: ")

# for char in text:
#     if text.count(char) ==1:
#         print("first non-repeating charceter:", char)
#         break
# else:
#     print("No non-repeating character found")

number = [1,2,3,4,5,6]
result = ["Even" if n%2==0 else "odd" for n in number]

print(result)
