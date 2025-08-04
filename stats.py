def get_num_words(text):
    split_text = text.split()

    count = 0

    for word in split_text:
        count+=1
    return count

def get_num_char(text):
    flat_text = text.lower()
    char_count = {}
    for char in flat_text:
        if char.isalpha() and char in char_count:
            char_count[char] +=1
        elif char.isalpha():
            char_count[char] = 1
    return char_count

def sort_on(items):
    return items ["num"]

def sort_char(char_dict):
    char_list = []
    for char in char_dict:
        char_list.append({"char":char,"num":char_dict[char]})
    char_list.sort(reverse=True, key=sort_on)
    return char_list
    

