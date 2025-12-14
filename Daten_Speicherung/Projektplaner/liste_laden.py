import pickle

with open('liste.dat', 'rb') as stream:
    liste = pickle.load(stream)

print(liste)




