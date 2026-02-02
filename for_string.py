#Kirjutage programm, mis käib läbi iga tähe sõnes ja prindib selle välja.


text = "Python"
lenght = len(text)
print(lenght)
# for i in text:
#     print(i)


# Prindi sõna tagurpidi(viimases tähest esimeseni)

for letter in range(len(text) - 1, -1, -1):
    print(text[letter])