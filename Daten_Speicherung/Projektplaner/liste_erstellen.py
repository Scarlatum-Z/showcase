import pickle


liste = [1,2,3]
with open('liste.dat', 'wb') as stream:
    pickle.dump(liste, stream)



