import pandas as pd
from sqlalchemy import create_engine

# 配置连接地址
engine = create_engine('mysql+pymysql://root:root@localhost:3306/travel')

# 设置 CSV 文件路径（你可以修改为自己的）
csv_file = '../XieCheng/travel_data.csv'  # 例如：'C:/Users/you/Desktop/products.csv'

# 设置要导入的表名
table_name = 'travel'  # 例如：'products'

# 读取 CSV 文件为 DataFrame
df = pd.read_csv(csv_file)

# 写入数据库（如果表存在就追加，不存在就新建）
# 方法解释：
# - if_exists='append'：追加写入
# - if_exists='replace'：覆盖表
# - if_exists='fail'：默认值，表存在时报错
df.to_sql(name=table_name, con=engine, index=False, if_exists='append')

print(f"成功导入 {csv_file} 到 MySQL 表 `{table_name}`")
