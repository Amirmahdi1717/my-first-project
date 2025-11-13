from bs4 import BeautifulSoup
import requests
import csv
import datetime
from flask import Flask , request,redirect

app = Flask(__name__)



@app.route('/signup_form')
def signup_form():
    return'''
    <h2>Signup Page</h2>
    <form action="/signup" method="post">
        Username: <input name="username"><br>
        Password1: <input name="password1" type="password"><br>
        Password2: <input name="password2" type="password"><br>
        <input type="submit" value="Signup">
    </form>
    ''' 

users = {}




@app.route('/signup', methods=['GET', 'POST'])
def signup():
    

    global users
    if request.method == 'POST':
        username = request.form['username']
        pass1 = request.form['password1']
        pass2 = request.form['password2']    
        if pass1 == pass2:
            users[username] = pass1
            with open ("data3.csv","r") as myfile1 :
                reader = csv.reader(myfile1)
                for row in list(reader) :
                    if [username] == row :
                        return  redirect("/signup_form")
                   
            with open ("data3.csv","a",newline="",encoding= "utf-8") as myfile :
                            writer = csv.writer(myfile)
                            writer.writerow([username])
                            # writer.writerow([f"{username}",f"{pass1}"])
    
            return redirect("/prices")
          
        else:
            return "passwords don't match"
    else:
        return 'please sign up first'



@app.route('/prices')
def prices():
    url = "https://alanchand.com"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    all_buy_prices = soup.find_all('td', {'class': 'buyPrice'})
    all_sell_prices = soup.find_all('td', {'class': 'sellPrice'})
    all_name = soup.find_all('td', {'class': 'currName'})
    all_gold_name = soup.find_all("a",{"class" : "fs-6 fw-bold"})
    all_gold_prices = soup.find_all("span",{"class" : "priceSymbol up fs-4 fw-bold"})


    result1 = f"<h2>قیمت‌ها در {datetime.datetime.now().strftime('%H:%M:%S')}</h2>"


    for name, buy, sell  in zip(all_name, all_buy_prices, all_sell_prices):
        n = name.get_text()
        b = buy.get_text()
        s = sell.get_text()
        result1 += f"{n} ➜ خرید: {b} | فروش: {s}<br>"
    result1 += "<br><h3>طلا و سکه</h3>"  
    all_gold_name = soup.find_all("a",{"class" : "fs-6 fw-bold"})  
    all_gold_prices = soup.find_all("span",{"class" : "priceSymbol up fs-4 fw-bold"})
    for goldname , goldprice in zip(all_gold_name,all_gold_prices) :
        gn = goldname.get_text()
        gp = goldprice.getText()
        result1 += f"{gn} ➜ {gp}  |"   

    result1 += "</div>"
    return result1  


# @app.route('/login_form')
# def login_form():
#     return '''
#     <h2>Login Page</h2>
#     <form action="/login" method="post">
#         Username: <input name="username"><br>
#         Password: <input name="password" type="password"><br>
#         <input type="submit" value="Login">
#     </form>
#     '''


# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#         with open ("data3.csv","r") as myfile3 :
#          reader = csv.reader(myfile3)
#          for row in reader :
#              if [username] == row[0] and [password] == row[1] :
#                  return redirect ("/prices")
#              else :
#                  return redirect("/login_form")    



               









        