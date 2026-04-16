with open ("Draft.txt", "r") as t: #Open
    story = t.read()
 #r=read, w=write, a=append

inword = set() #set
startword = -1
#instead of list, we used set
#set cant duplicate, unordered, in hash table form(faster to find)

wstart = "<"
wend = ">"

for i, char in enumerate(story):
    if char == wstart:
        startword = i

    if char == wend and startword != -1:
        word = story[startword:i + 1]
        inword.add(word)
        startword = -1

answers={}
#{}dictionories : users = [{"name": "Amirul", "role": "Designer"}]
#[]list : users = { "name": [Amirul], [Fitri]}

for word in inword:
    answer = input("Enter your "+ word + ": ")
    answers[word] = answer

for word in inword:
    story = story.replace( word, answers[word])

print(story)

