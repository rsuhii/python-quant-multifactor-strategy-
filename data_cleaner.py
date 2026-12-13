import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df=pd.read_csv("D:\\喵\\history_A_stock_k_data.csv")
df=df.dropna()
df=df.drop_duplicates()
df['date']=pd.to_datetime(df['date']) 
df['close']=df['close'].astype(float)
df['code']=df['code'].astype(str) 
df['volume']=df['volume'].astype(float)
df=df.replace('--', 0) 
df=df.sort_values(['code','date']) 
df =df[df['close']>0] 
df['return']=df.groupby("code")['close'].pct_change()
df=df.dropna()
df.to_csv("D:\\喵\\history_A_stock_k_data.csv",index=False)