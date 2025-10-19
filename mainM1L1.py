meme_dict = {
            "67": "ne olduğunu bende bilmiyorum saçma",
            "daaaam": "şaşırmak veya birşeye yakıştırmak",
            }

word = input("Anlamadığın bir kelime yaz): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("burda boyle bir sey yok")
