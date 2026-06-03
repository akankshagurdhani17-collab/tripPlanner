from flask import Flask,render_template,request
from google import genai

from dotenv import load_dotenv
import os

from urllib3.util import url
load_dotenv()

key = os.getenv("gemini_api_key")
app=Flask(__name__)
@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':

        n1=request.form['inp1']
        n2=int(request.form['inp2'])
        n3=request.form['inp3']
        n4=int(request.form['inp4'])
        n5=int(request.form['inp5'])
        n6=request.form['inp6']
        n7=request.form['inp7']
        n8=request.form['inp8']
        n9=request.form['inp9']
        n10=int(request.form['inp10'])


        client = genai.Client(api_key=key)

        response = client.models.generate_content(
            model="gemini-3.5-flash", contents=f"hii, I am {n1},my age is {n2}"
                                               f" and we are planning a trip to {n3} for {n4} days "
                                               f"we are {n5} people and our budget is {n10} we will be travelling by {n8} to "
                                               f"{n3} and the season "
                                               f"in which we will be going is {n6} kindly plan all the "
                                               f"visiting tourist places according to the weather there and give enter ticket fee of "
                                               f"each place and suggest transport facilities as well"
                                               f"please give a list of good {n7} hotels from where it will be easy to travel to "
                                               f"desired location"
                                               f"Suggest local food and plan breakfast,lunch and dinner according to the places"
                                               f"suggest local gifts we can buy for our friends and family so plan a trip for us "
                                               f"and give output in html format and dont add extra information"
        )

        return render_template('result.html',result=response.text)

#app.run(debug=True)