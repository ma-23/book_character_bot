def word_count(text):
    words = len(text.split())
    print(f"Found {words} total words")
def each_character_count(text):
    dic = {}
    for char in text:
        char = char.lower()
        if char in dic:
            dic[char] +=1
        else:
            dic[char] = 1
    return dic

def helper(item):
    return item["num"]

def sort_dic(dictionary):
    array = []
    for item in dictionary:
        temp = {}
        temp["char"] = item
        temp["num"] = dictionary[item]
        array.append(temp)
    #Now, we need to sort.First, create the helper function, then use the sort method.
    array.sort(reverse=True,key=helper)
    return array


