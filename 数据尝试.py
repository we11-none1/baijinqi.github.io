import pandas
df = pandas.read_csv('各院校历年数据采集.csv')
new_df = df[df['总分'] != '--']
new_df = df[df['专业'] != '--']
new_df = df[df['政治'] != '--']
new_df = df[df['专业课一'] != '--']
new_df = df[df['专业课二'] != '--']
new_df = df[df['录取年份'] == 2026]
# print(new_df)
zydata = new_df.groupby('专业')['总分'].max().sort_values(ascending=False).head(10).reset_index(name="最高分数")
print('=============专业最高分TOP10==============')
print(zydata)