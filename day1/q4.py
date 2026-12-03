word="university"
def count_vowels(name):
    count=0
    name=name.lower()
    for letter in name:
        if letter=='a' or letter=='e' or letter=='i' or letter=='o' or letter=='u':
            count=count+1
    return count
count=count_vowels(word)
print("Number of vowels is ", count)