from alpaca.trading.client import TradingClient
API_KEY = 'PK8M7I2H9FQ9QJ598VZF'
SECRET_KEY = 'bqvl3aGLPTGEHlPK3SLba3SRftOD85i46hyifKbz'
trading_client = TradingClient(API_KEY, SECRET_KEY)


#gives cash balance
f = trading_client.get_account()
for x in f:
    global cas
    cas = f.cash

#Storage
def toBinary(a):
    p = []
    r = ''
    i = 0
    for x in a:
        p.append(x)
        i += 1
    for x in range(i):
        r += str(p[-1])
        p.pop(-1)
    return r
def oright(stock='', wisdom='', file='storage'):
    import sqlite3
    stock3 = toBinary(stock)
    if file == 'storage':
        #file
        connection = sqlite3.connect("storage.db")
        print(connection.total_changes)
        cursor = connection.cursor()
        #stock and we save all to stocks
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {stock3} (wisdom REAL)")
        #print('table '+stock3+' successfully created')
        cursor.execute(f"INSERT INTO {stock3} VALUES ('{str(wisdom)}')")
        #print('successfully stored:'+stock3)
        connection.commit() 
        connection.close()
    

def oread(stock='', wisdom='', file='storage', all=False):
    import sqlite3
    stock3 = toBinary(stock)
    if file == 'storage':
        connection = sqlite3.connect("storage.db")
        cursor = connection.cursor()
        #no time for old
        try:
            rows = cursor.execute(
                "SELECT wisdom FROM "+stock3+" ",
            ).fetchall()
            return rows
        except:
            #print("no such table as: "+stock)
            return 1
        

def update(stock='', wisdom=''):
    import sqlite3
    stock3 = toBinary(stock)
    connection = sqlite3.connect("storage.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"INSERT INTO {stock3} VALUES ('{wisdom}')")
    except:
        #print("no such table as: "+stock)
        return 1

#Historical data functionality
import time
def nnn(stock):
    import pandas as pd
    import yfinance as yf
    start = time.time()
    global data
    pd.set_option('display.max_rows', None) 
    x = yf.Ticker(stock)
    g = x.history('max')
    pd.set_option('display.max_rows', None) 
    try:
        data = g['Close'].to_list()
        return data
    except:
        try:
            oread('blacklist', all=True)
        except:
            #print('blacklisted')
            try:
                update('blacklist', stock)
            except:
                oright('blacklist', stock)

#erase function for sqllite3
def erase(stock):
    try:
        import sqlite3
        connection = sqlite3.connect("storage.db")
        cursor = connection.cursor()
        cursor.execute(f"DROP TABLE {toBinary(stock)};")
        connection.commit() 
        connection.close()
    except:
        pass

#yearly checkup
def weekly():
    global list
    list = {}
    f = open('symbols.txt', 'r')
    read = f.readlines()
    #to understand where it loops
    for x in read:
        try:
            funnn = oread('blasklist', all=True)
            if x in str(funnn):
                continue
            else:
                pass
        except:
            pass
        
        if oread(x) == 1:
            pass #if there is nothing in there
        else:
            continue #if there is something already present

        print(oread(x))
        avera_ge = 0
        data = nnn(x)
        number_for_history = 0
        num = 0
        try:
            for i in data:
                number_for_history += float(i)
                num += 1
            avera_ge = number_for_history/num
            oright(x, avera_ge)
        except:
            continue
        try:
            prince = real_time_price(x.strip())
            oread(x)
            if float(avera_ge) >= float(prince):
                list[str(x)] = str(float(avera_ge))
                print(x)
            else:
                print(x+' is not worth investing in at the moment') 
        except:
            continue
    


#real time data
import datetime, requests
import pandas as pd
from requests.exceptions import ConnectionError
from bs4 import BeautifulSoup
#TODO: the try and except didn't work so I'm just gonna use the time.sleep(10) method
i = 1
#time.sleep(10) #this one is for the tii to work
def real_time_price(stock_code):
    #IMPORT LIBRARIES
    from bs4 import BeautifulSoup
    import requests
    #REQUEST WEBPAGE AND STORE IT AS A VARIABLE
    page_to_scrape = requests.get(f"https://www.google.com/finance/quote/{stock_code}:NASDAQ?hl=en")
    #USE BEAUTIFULSOUP TO PARSE THE HTML AND STORE IT AS A VARIABLE
    soup = BeautifulSoup(page_to_scrape.text, 'html.parser')
    #FIND ALL THE ITEMS IN THE PAGE WITH A CLASS ATTRIBUTE OF 'TEXT'
    #AND STORE THE LIST AS A VARIABLE
    quotes = soup.findAll('div', attrs={'class':'YMlKec fxKbKc'})
    global price
    for quote in quotes:
        import re
        trim = re.compile(r'[^\d.,]+')
        price = trim.sub('', quote.text)
    if quotes == []: #if wrong stock exchange (NYSE)
        page_to_scrape = requests.get(f"https://www.google.com/finance/quote/{stock_code}:NYSE?hl=en")
        #NYSE
        #USE BEAUTIFULSOUP TO PARSE THE HTML AND STORE IT AS A VARIABLE
        soup = BeautifulSoup(page_to_scrape.text, 'html.parser')
        #FIND ALL THE ITEMS IN THE PAGE WITH A CLASS ATTRIBUTE OF 'TEXT'
        #AND STORE THE LIST AS A VARIABLE
        num = soup.findAll('div', attrs={'class':'YMlKec fxKbKc'})
        for nums in num:
            import re
            trim = re.compile(r'[^\d.,]+')
            price = trim.sub('', nums.text)
        return price

#balance
def acc():
    from alpaca.trading.client import TradingClient
    api_key = 'PK8M7I2H9FQ9QJ598VZF'
    secret_key = 'bqvl3aGLPTGEHlPK3SLba3SRftOD85i46hyifKbz'
    trading_client = TradingClient(api_key=api_key, secret_key=secret_key)
    f = trading_client.get_account()
    z = f.cash
    return z


#daily analysis of variety buying
def day_ana():

    actual_balance = float(acc())
    
    #order list from least to greatest
    try:
        numbers_sorted = sorted(list)
    except:
        print('nothing to sort')
        return 1
    
    from type1_ST import file
    import threading as t
    #change this for now
    for x in numbers_sorted:
    #    print(x)
    #    pool.submit(file, x)
        #will try threading as it is less cpu intensive
        t.Thread(target=file, args=(x,)).start()


#date grabber
def date():
    i = 0
    #if server crashes before sold all
    from alpaca.trading.client import TradingClient
    api_key = 'PK8M7I2H9FQ9QJ598VZF'
    secret_key = 'bqvl3aGLPTGEHlPK3SLba3SRftOD85i46hyifKbz'

    trading_client = TradingClient(api_key=api_key, secret_key=secret_key)

    f = trading_client.get_all_positions()
    attend = []
    for x in f:
        g = x.symbol
        attend.append(g)

    from type1_ST import file
    import threading as t

    if attend == []:
        #no stocks since
        pass
    else:
        #there are stocks
        for x in attend:
            t.Thread(target=file, args=(x,)).start()
        
    f = open('symbols.txt', 'r')
    read = f.readlines()
    #to understand where it loops
    for x in read:
        if 'blacklist' in str(oread(x)):
            print(x)
            continue
        else:
            erase(x)
    
    #this should become an every morning thing
    done = 0
    while True:
        import time
        t = time.asctime(time.localtime(time.time()))
        local_time = t.split()
        #print('waiting...')
        #time.sleep((60*2))
        from datetime import date
        today = date.today()
        import calendar
        weekday_number = today.weekday()
        day_name = calendar.day_name[weekday_number]
        if day_name == "Sunday" or day_name == "Saturday":
            if i == 0:
                f = open('symbols.txt', 'r')
                read = f.readlines()
                for x in read:
                    try:
                        erase(x)
                    except:
                        pass
                print("Erased.")
                i += 1
            continue #should be continue but I am currently testing
        if int(local_time[3][:2]) <= 17: 
            if done == 1:
                pass
            else:
                print('Starting Gathering of Data...')
                weekly()
                done = 1
        else:
            if done == 1: #doesn't stop from redoing the code in the same day
                print(oread('ZYXI'))
                #do the processes
                print('Gambling...')
                day_ana()
                i = 0
                done = 0
            else:
                pass

if __name__ == '__main__':
    from wakepy import keep
    with keep.running():
        date()