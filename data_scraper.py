import baostock as bs
import pandas as pd
lg = bs.login()
print('login respond error_code:'+lg.error_code)
print('login respond  error_msg:'+lg.error_msg)
stocks=[ "sz.300059", "sz.300033", "sh.601519", "sz.300803", "sh.601318", "sh.600030", "sh.601688", "sh.601211", "sh.601066", "sh.601995", "sh.600837", "sh.000166", "sz.000776", "sh.600999", "sh.601881", "sh.601788", "sh.600958", "sh.601377", "sz.002736", "sh.601108",  "sh.601696", "sz.002673", "sh.600369", "sh.600109",  "sh.601901", "sh.600061", "sh.601555", "sz.002797", "sh.601099", "sz.000783", "sz.000728", "sz.000750", "sh.601198", "sz.000686", "sz.002500", "sh.601375", "sz.002939", "sh.601236", "sz.000987", "sh.600155", "sh.601162"]
all_data=[]
for code in stocks:
    rs = bs.query_history_k_data_plus(code,
    "date,code,close,volume",
    start_date='2023-01-01', end_date='2026-12-12',
    frequency="d", adjustflag="3")
    print('query_history_k_data_plus respond error_code:'+rs.error_code)
    print('query_history_k_data_plus respond  error_msg:'+rs.error_msg)
    data_list = []
    while (rs.error_code == '0') & rs.next():
        data_list.append(rs.get_row_data())
    result = pd.DataFrame(data_list, columns=rs.fields)
    profit_list = []
    rs_profit = bs.query_profit_data(code=code, year=2023, quarter=4)
    while (rs_profit.error_code == '0') & rs_profit.next():
        profit_list.append(rs_profit.get_row_data())
    result_profit = pd.DataFrame(profit_list, columns=rs_profit.fields)
    balance_list = []
    rs_balance = bs.query_balance_data(code=code, year=2023, quarter=4)
    while (rs_balance.error_code == '0') & rs_balance.next():
        balance_list.append(rs_balance.get_row_data())
    result_balance = pd.DataFrame(balance_list, columns=rs_balance.fields)
    if not result_profit.empty and not result_balance.empty:
        result['ROE'] = result_profit.iloc[0]['roeAvg']
        result['Debt'] = result_balance.iloc[0]['liabilityToAsset']
    else:
        result['ROE']=None
        result['Debt']=None
    all_data.append(result)
final_table=pd.concat(all_data,ignore_index=True)
final_table.to_csv("D:\\喵\\history_A_stock_k_data.csv", index=False)
print(final_table)
bs.logout()