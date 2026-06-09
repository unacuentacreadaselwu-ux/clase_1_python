meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            }

pr = input("Ingrese una palabra desconocida (EN MAYUSCULAS) : ")

if pr in meme_dict.keys():
    print(meme_dict[pr])
else:
    print("Tu palabra:",pr,"No la encontre.")
