import requests , os
import ast , random , smtplib

receiver_email = "dummy696164@gmail.com"
sender_email = "m36330974@gmail.com"
password_email = os.getenv("PASSWORD")
news_api_key = os.getenv("NEWS_API")

paras_news = {
    "apiKey":news_api_key,
    "qInTitle":"Reliance Industries",
    "pageSize": 100,
}
news_url = "https://newsapi.org/v2/everything?"
response = requests.get(url=news_url , params=paras_news)
json_data = response.json()
articles = json_data['articles']

def choose_article():
    random_num = random.randint(0,49)
    news = articles[random_num]["title"]
    descr = articles[random_num]["description"]
    return f"{news} \n More Information: {descr}"

stock_api_key = os.getenv("STOCK_API")
params = {
    "function":"TIME_SERIES_DAILY",
    "symbol":"RELIANCE.BSE",
    "apikey":stock_api_key,
}
stock_url = "https://www.alphavantage.co/query?"
# response = requests.get(url=stock_url , params=params)
# response.raise_for_status()

# print(response.status_code)
with open("reliance_stocks.txt","r") as new_file:
      raw_data = new_file.read()
json_data = ast.literal_eval(raw_data)
stock_dates = sorted(json_data['Time Series (Daily)']) # List of all Keys

for date in range(len(stock_dates)-1 , -1 , -1):
    closing_stock_today = json_data['Time Series (Daily)'][stock_dates[date]]['4. close']
    closing_stock_yesterday = json_data['Time Series (Daily)'][stock_dates[date-1]]['4. close']
    diff_stocks = float(closing_stock_today) - float(closing_stock_yesterday)
    if abs(diff_stocks) > 30:
        print(f"{stock_dates[date]} --> {stock_dates[date-1]}")
        print(f"Reliance Industries Saw a Difference in its Valuation by ${diff_stocks} Billion\n")
        # with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        #     connection.starttls()
        #     connection.login(user=sender_email , password=password_email)
        #     connection.sendmail(from_addr=sender_email , to_addrs=receiver_email , msg=f"Subject:Reliance Stocks Fluctuated by ${diff_stocks} billion Compared to the Previous Day \n\n"
        #                                                                      f"{choose_article()}".encode("utf-8"))
    # print(f"The Market for Reliance Industries Closed at {closing_stock} Billon USD on {stock_dates[date]}")




