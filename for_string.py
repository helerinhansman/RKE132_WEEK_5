#kirjutage programm, mis käib läbi iga tähe sönes ja prindib selle välja

text = "python"

# for i in text:
#     print(i)

#prindi söna taguspidi (viimasest esimeseni, iga täht eraldi reale taguspidi järjekorras)

lenght = len(text)
print(lenght)

for i in range(len(text) -1, -1, -1):
    print(text[i])

