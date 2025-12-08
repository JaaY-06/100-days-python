sentence=input("Enter a Sentence: ")
words= sentence.lower().split()
print(words)
cnt=0
wrd_cnt={}
# for word in words: slower approach not very efficient coz of bruteforce checking of each and every word
#     cnt=0
#     for word_2 in words:
#         if word_2==word:
#             cnt+=1
#         else:
#             continue
#     if word in wrd_cnt:
#         wrd_cnt.update({word:cnt})
#     else:
#         wrd_cnt.update({word:cnt})

# for dict_item in wrd_cnt.items():
#     print(dict_item[0],":",dict_item[1])

for word in words:  # More efficient approach
    if word in wrd_cnt:
        wrd_cnt[word]+=1
    else:
        wrd_cnt[word]=1

for key, value in wrd_cnt.items():
    print(f"{key}:{value}")