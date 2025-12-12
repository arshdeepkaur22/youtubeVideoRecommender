import streamlit as st
import pandas as pd
import pickle
from IPython.display import YouTubeVideo


st.title("Youtube video recommender system")

with open('videos_dict.pkl','rb') as f:
    videos_dict=pickle.load(f)

with open('similarity.pkl','rb') as f:
    similarity=pickle.load(f)

df=pd.DataFrame(videos_dict)

def recommend(video):
    index=int(df[df['title']==video].index[0])
    new= sorted(list(enumerate(similarity[index])),reverse=True, key=lambda x:float(x[1]))
    for row_index,score in new[1:6]:
        st.write(df.loc[row_index,'link'])
        st.video(df.loc[row_index,'link'])
    





option=st.selectbox('Select a video',df['title'].values)
if st.button('Recommend'):
    st.write('Recommendations for:', option)
    recommend(option)
    