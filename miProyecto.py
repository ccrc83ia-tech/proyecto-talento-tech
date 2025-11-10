import pandas as pd
import numpy as np


url="C:\proyectoFinal\proyecto-talento-tech\TikTok_songs_2022.csv"

def analisisEstadistico(df):
    
    return np.info(df)
    

'''
Extrae un data frame
'''
def extraerDF(url):    
    
    df=pd.read_csv(url)
    
    return df.copy()




print(analisisEstadistico(extraerDF()))