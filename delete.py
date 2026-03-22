import pickle
import numpy as np
import sys

if len(sys.argv) < 2:
    print("ERROR")
    exit()

name_to_delete = sys.argv[1]

with open('data/names.pkl','rb') as f:
    names=pickle.load(f)

with open('data/faces_data.pkl','rb') as f:
    faces=pickle.load(f)

names=np.array(names)

indexes=np.where(names==name_to_delete)[0]

if len(indexes)==0:
    print("NOTFOUND")
    exit()

updated_names=np.delete(names,indexes).tolist()
updated_faces=np.delete(faces,indexes,axis=0)

with open('data/names.pkl','wb') as f:
    pickle.dump(updated_names,f)

with open('data/faces_data.pkl','wb') as f:
    pickle.dump(updated_faces,f)

print("DELETED")