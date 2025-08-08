from tkinter import *
from tkinter import ttk
import requests

def data_get():
    city = city_name.get()
    api_key = "efbd4ac8b90d8360ae85029ffd29ec74"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    
    data = requests.get(url).json()

    if data.get("cod") != 200:
        weather_label1.config(text="N/A")
        w_label1.config(text="City not found")
        temp_label1.config(text="N/A")
        per_label1.config(text="N/A")
        return

    weather_label1.config(text=data['weather'][0]['main'])
    w_label1.config(text=data['weather'][0]['description'])
    temp_label1.config(text=str(int(data['main']['temp'] - 273.15)))  # Kelvin to Celsius
    per_label1.config(text=data['main']['pressure'])

# Main window
win = Tk()
win.title("My Weather App")
win.config(bg="lightblue")
win.geometry("520x570")

# Title
name_label = Label(
    win, text="My Weather App",
    font=("Times New Roman", 30, "bold"),
    bg="lightblue"
)
name_label.place(x=25, y=50, height=50, width=450)

# City selection
city_name = StringVar()
list_name = ["Delhi", "Himachal", "Bihar", "Rajasthan", "Kashmir", 
             "Punjab", "Haryana", "Uttar Pradesh", "Maharashtra", "Gujarat"]

com = ttk.Combobox(
    win, values=list_name,
    font=("Times New Roman", 15),
    textvariable=city_name
)
com.place(x=25, y=120, height=50, width=450)

# Weather info labels
weather_label = Label(win, text="Weather Climate", font=("Times New Roman", 20))
weather_label.place(x=25, y=260, height=50, width=210)

weather_label1 = Label(win, text="", font=("Times New Roman", 20))
weather_label1.place(x=250, y=260, height=50, width=210)

w_label = Label(win, text="Weather Description", font=("Times New Roman", 17))
w_label.place(x=25, y=330, height=50, width=210)

w_label1 = Label(win, text="", font=("Times New Roman", 17))
w_label1.place(x=250, y=330, height=50, width=210)

temp_label = Label(win, text="Temperature (°C)", font=("Times New Roman", 20))
temp_label.place(x=25, y=400, height=50, width=210)

temp_label1 = Label(win, text="", font=("Times New Roman", 20))
temp_label1.place(x=250, y=400, height=50, width=210)

per_label = Label(win, text="Pressure", font=("Times New Roman", 20))
per_label.place(x=25, y=470, height=50, width=210)

per_label1 = Label(win, text="", font=("Times New Roman", 20))
per_label1.place(x=250, y=470, height=50, width=210)

# Button
done_button = Button(
    win, text="Done", font=("Times New Roman", 20, "bold"),
    bg="pink", fg="black", command=data_get
)
done_button.place(x=200, y=190, height=50, width=100)

win.mainloop()
