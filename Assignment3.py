text=input("enter text")
cleaned=text.replace(" ","").lower()
if cleaned==cleaned[::-1]:
    print("palindrome")
else:
    print("not a palindrome")
words=text.split()
word_count=len(words)
print("word count",word_count)
vowels="aeiouAEIOU"
vowel_count=0
for ch in text:
    if ch in vowels:
        vowel_count+=1
print("vowels count",vowel_count)
