from stats import word_count,each_character_count,sort_dic
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()


def print_report(text,array):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    word_count(text)
    print("--------- Character Count -------")
    for item in array:
        char = item["char"]
        if char.isalpha():
            print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")





def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    text = get_book_text(sys.argv[1]) #contain the text
     # how many word count 
    dic = each_character_count(text)# turn into dictionary 
    
    sorted_array = sort_dic(dic)#turn into a list of dictionaries a sorted one.
    print_report(text,sorted_array)






main()