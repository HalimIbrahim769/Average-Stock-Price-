if __name__ == '__main__':
    pass

stl = False


def file(answer):    
#real time data

    #saving data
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
        #print('tobinary = '+str(r))
        return r
    def oright(stock='', wisdom='', file='old'):
        import sqlite3
        stock3 = toBinary(stock)
        if file == 'old':
            #file
            connection = sqlite3.connect("old.db")
            print(connection.total_changes)
            cursor = connection.cursor()
            #stock and we save all to stocks
            cursor.execute(f"CREATE TABLE IF NOT EXISTS {stock3} (wisdom REAL)")
            print('table '+stock3+' successfully created')
            cursor.execute(f"INSERT INTO {stock3} VALUES ('{str(wisdom)}')")
            print('successfully stored:'+stock3)
            connection.commit() 
            connection.close()
        

    def oread(stock='', wisdom='', file='old'):
        import sqlite3
        stock3 = toBinary(stock)
        if file == 'old':
            connection = sqlite3.connect("old.db")
            cursor = connection.cursor()
            #no time for old
            try:
                rows = cursor.execute(
                "SELECT wisdom FROM "+stock3+" ",
                ).fetchall()
                return rows[0][0]
            except:
                print('no such thing as: '+stock)
                return 1
        else:
            connection = sqlite3.connect("storage.db")
            cursor = connection.cursor()
            #no time for old
            try:
                rows = cursor.execute(
                "SELECT wisdom FROM "+stock3+" ",
                ).fetchall()
                return rows[0][0]
            except:
                print('no such thing as: '+stock)
                return 1
    def update(stock='', wisdom=''):
        import sqlite3
        stock3 = toBinary(stock)
        connection = sqlite3.connect("old.db")
        cursor = connection.cursor()
        cursor.execute(f"INSERT INTO {stock3} VALUES ('{wisdom}')")



    #day cycle
    def dayt():
        o = 0
        global day
        day = 0 
        #while True:
        tun = time.asctime(time.localtime(time.time()))
        global localtime
        localtime = tun.split()
        o += 1
        i = 0
        s = ''
        team = []
        for x in localtime[3]:
            if i == 2:
                team.append(s)
                s = ''
                i = 0
                continue
            else:
                s += str(x)
                i += 1
        global tii, k
        tii = int(team[0])
        k = (team[1])
        #print(f'{tii}:{k}')
        if int(tii) == 0:
            day = 1



    #wisdom of the crowd
    import time
    def nnn(stock):
        import pandas as pd

        import yfinance as yf
        try:
            pd.set_option('display.max_rows', None) 
            print('data')
            x = yf.Ticker(stock)
            g = x.history('max')
            data = g['Close'].to_list()
            return data
        except:
            print("didn't work")
            return 0
    def stor(o=''):
        print('start')
        from yahoofinancials import YahooFinancials
        numbers = 0
        ni = 0
        numbers += 1
        import pandas as pd
        import yfinance as yf
        try:
            data = nnn(o)
            period = data
        except:
            print('data did not work')
            return 0
        historical = 0
        num = 0
        for x in period:
            historical+=float(x)
            num += float(1)
        try:
            historical /= num
        except:
            print('division by zero')
            return 1
        #print('historical: '+str(historical))
        
        oright(o, historical)
        global done
        done = 1



    #alpaca mechanic
    def marketorder(symbol='AAPL', qty=1, side='buy', type='market', time_in_force='gtc'):
        import requests, json
        global api_key, secret_key
        api_key = 'PK8M7I2H9FQ9QJ598VZF'
        secret_key = 'bqvl3aGLPTGEHlPK3SLba3SRftOD85i46hyifKbz'
        base_url = 'https://paper-api.alpaca.markets'
        orders_url = "{}/v2/orders".format(base_url)

        data = {
            'symbol': symbol,
            'qty': qty,
            'side': side,
            'type': type,
            'time_in_force': time_in_force
        }

        r = requests.post(orders_url, headers={'APCA-API-KEY-ID': api_key, 'APCA-API-SECRET-KEY': secret_key}, json=data)
        
        print('marketorder')

        return json.loads(r.content)



    #use of data
    def use_data(stock, pr): 
        global p
        p = ''
        read = oread(stock)
        print(stock)
        print('price: '+str(pr))
        print('read: '+str(read))

        #if we are broke
        import alpaca_trade_api as ta
        api = ta.REST()
        account = api.get_account()
        
        if float(account.cash) <= 0:
            return 0 #broke

        if float(read) >= float(pr):
            #purchase
            print('purchase')
            div = float(read)/float(pr)
            print(div)
            marketorder(str(stock.strip()), qty=int(div))
            print('bought: '+str(stock))
        elif float(read) < float(pr):    
            #sell
            from alpaca.trading.client import TradingClient

            trading_client = TradingClient(api_key=api_key, secret_key=secret_key)
            
            atten = []

            f = trading_client.get_all_positions()
            for x in f:
                z = x.qty
                g = x.symbol
                #check if bought yet
                atten.append(g)
                if atten == []:
                    break #stock has not been bought yet
                else:
                    if stock == g:
                        marketorder(str(stock.strip()), qty=x, side='sell')
                        print('sold: '+str(stock))
                        break
            stl = True
        p = 'done'




    #User Interface
    def user(inr):
        try:
            import sqlite3
            connection = sqlite3.connect("old.db")
            cursor = connection.cursor()
            cursor.execute(f"DROP TABLE {toBinary(inr)};")
            connection.commit() 
            connection.close()
        except:
            pass
        stor(inr)
    def real_time_data(stock):
        user(stock)
        while True:
            #time without threading
            dayt()
            if tii == (17):
                if stl == True:
                    break
                else:
                    continue
            elif int(tii) == 17:
                if int(k) >= 30:
                    pass
            elif int(tii) > 17:
                    pass
            else:
                print('not time yet...')
                continue
            
            #USED TO BE TRY: HERE
            import datetime, requests
            import pandas as pd
            from requests.exceptions import ConnectionError
            from bs4 import BeautifulSoup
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
                for quote in quotes:
                    import re
                    trim = re.compile(r'[^\d.,]+')
                    price = trim.sub('', quote.text)
                    return price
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
            tim = real_time_price(stock.strip()) #if still error do toBinary before entering these variables
            #try:
            use_data(stock=stock, pr=tim)
            #except:
            #    print('the account checking for '+stock+' is not working')
            #    oright(stock, 'blacklist','storage')
            #    break


    real_time_data(answer)

    """
        import threading as t
        b = t.Thread(target=dayt)
        b.start()
        print("intro to pool")
        z = t.Thread(target=real_time_data, args=(answer,))
        z.start()
        b.join()
        z.join()
    """