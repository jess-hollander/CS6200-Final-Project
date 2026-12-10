import pandas as pd, numpy as np, time, torch, os
from sentence_transformers import SentenceTransformer
torch.set_num_threads(4)
df=pd.read_parquet('postings_clean.parquet')
m=SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2'); m.max_seq_length=256
texts=(df.title+'. '+df.description.str[:1500]).tolist()
os.makedirs('emb',exist_ok=True); C=5000
for i in range(0,len(texts),C):
    f=f'emb/{i:06d}.npy'
    if os.path.exists(f): continue
    np.save(f,m.encode(texts[i:i+C],batch_size=64,normalize_embeddings=True).astype(np.float32)); print(i,time.strftime('%X'),flush=True)
print('done',flush=True)
