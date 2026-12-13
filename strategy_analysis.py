import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("D:\\喵\\history_A_stock_k_data.csv")
df['date'] = pd.to_datetime(df['date']) 
def strategy(row):
    if row['ROE'] > 10:         
        if row['Debt'] < 60:     
            return 'A_优质股'    
        else:
            return 'B_高风险股'  
    else:
        if row['Debt'] < 60:
            return 'C_稳健股'   
        else:
            return 'D_垃圾股'  
df['等级'] = df.apply(strategy, axis=1)
print("股票策略等级 ")
print(df[['code', 'ROE', 'Debt', '等级']].drop_duplicates('code').head())
df['ROE_等级'] = df.groupby('date')['ROE'].transform(
    lambda x: pd.qcut(x, 5, labels=False, duplicates='drop')
)
perf= df.groupby(['ROE_等级',df['Debt']<60])['return'].mean() * 100
print("ROE等级与负债安全性组合的收益率(%) ")
print(perf)
split_date = df['date'].quantile(0.8)
test = df[df['date'] > split_date]
test_good = test[test['等级'] == 'A_优质股']
print("样本外检验")
print(f"全市场精准收益: {test['return'].mean() * 100:.4f}%")
print(f"策略优质股收益: {test_good['return'].mean() * 100:.4f}%")

