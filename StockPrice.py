#股价计算小程序
#定义变量
name = "传智播客"
stock_price = 19.99
stock_code = "003032"
stock_price_daily_growth_factor = 1.2
growth_days = 7
stock_price_growth = stock_price * stock_price_daily_growth_factor**growth_days

#字符串格式化
print(f"公司：{name}，股票代码：{stock_code}，当前股价：{stock_price}")
print("每日增长系数是：%s，经过%s天的增长后，股价达到了：%.2f"%(stock_price_daily_growth_factor,growth_days,stock_price_growth))
