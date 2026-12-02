# def greeting(name, surname):
#     return f"Hello, {name} {surname}"


# print(greeting("Gozal", "Ozotova"))


# from datetime import datetime


# def age(birthyear):
#     print(f" You are {datetime.now()}")
#     print(f" You are {datetime.now().year -birthyear} y.o")

# age(2006)
    
# def encrypt(s):
#     return len(s)

# def encrypted_print(xyz):
#     n = encrypt(xyz) #5 
#     for i in range(n):
#         newword = xyz[n::-2]
        
#         print (newword)
    
    
# encrypted_print("hello")


# def square(x):
#     return x**2

# print(square(4))
    

# square = lambda x: x**2
# print(square(5))


# square1 = lambda x: [x for i in range(len(x))]

# print(square1("testtest"))


# #default function parameter

# def greetings(name = "Guest"):
#     print(f"Hello {name}")
    
    
# greetings("Munisa")
# greetings()


#non efficient
# hi1 = lambda x= "Guest": print( f"Hello, {x}")
# hi1("Shoxruh")


#better return value in lambda
# hi = lambda x= "Guest": f"Hello, {x}"
# print(hi("Shoxruh"))
# print(hi())



# def reverse_word (word):
#     return word[::-1]

# print(reverse_word("Gozal"))



# # number of words
# user_data = input("Enter value: ").split()

# count = 0
# for item in user_data:
#     count += 1
# print( "number of words: " + str(count))


# # Counts vowels for each entered word (item of the list) 
# user_data = input("Enter value: ").split()
# for item in user_data:
#     count = 0
#     for c in item.lower():
#         if c in {"a", "e", "i", "o", "u"}:
#             count += 1
                
#     print(item + " " + str(count))


# ########Working example################### 
# a function call from another function,
#called get_user_data() function from count_vowels_function
####################################

# # def get_user_data():
# #     return input("Enter value: ").split()


# def count_vowels_by_word():
#     counts = list()
#     for item in get_user_data():
#         count = 0
#         for c in item.lower():
#             if c in {"a", "e", "i", "o", "u"}:
#                 count += 1
#         counts.append(item + " " + str(count))
#     return counts

# print(count_vowels_by_word())





####################
###Good practice: separate by pure functions, have input separate
############################
# def get_user_data():
#     return input().split()

# def count_vowels(data):
#     count = 0
#     for c in data.lower():
#         if c in {"a", "e", "i", "o", "u"}:
#             count += 1
#             return count
            
# user_data = get_user_data()
# for s in user_data:
#     print(s + " " + str(count_vowels(s)))   

##############################################
#GENERATING RANDOM WORD AND FREQUENCY OF VOWELS, Basic VERSION

# def output_vowel_freq(text):
#     vowels = "aieou"
#     count = 0
#     for char in text:
#         if char in vowels:
#             print(char) #print the vowel 
#             count+=1
            
#     print("Number of vowels", count) #print the count of vowels     
#     return count/len(text)

# frequency = output_vowel_freq("eurnawewiop")
# print("Frequency of vowels", frequency)


    

##################################################
#GENERATING RANDOM WORD AND FREQUENCY OF VOWELS, ADVANCED VERSION

# import random 
# import string 

# def generate_string(length):
#     letters= string.ascii_lowercase
#     print(letters)
#     return ''.join(random.choice(letters) for i in range(length))


# def output_vowel_freq(text):
#     if not text:
#         return 0.0
 
#     vowels = "aieou"  
#     vowels_count = sum(1  for char in text if char in vowels)
#     return vowels_count/len(text)

# word= generate_string(7)
# vowel_frequency = output_vowel_freq(word)
# print(word, vowel_frequency)

