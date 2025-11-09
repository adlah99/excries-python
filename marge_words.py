def marge_words(words):
    output=None
    if len(words)==0:
        output = ""
    else:
        output=words[0]
        if 1==len(words):
            return output
        else:
            for word in words[1:]:
                output += " " + word
    return output
w1=marge_words("manager")
print(w1)