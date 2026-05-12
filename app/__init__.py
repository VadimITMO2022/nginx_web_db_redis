from dash import Dash, dcc, html, Input, Output, dash_table
from redis import Redis
from main_read import calculate_data
import pandas as pd


app = Dash(__name__)
db = Redis(host="redis")
db.setnx('visitsCounter', 1)  # начальное значение счетчика 1

server=app.server

def get_visits():
    try:
        return db.incr('visitsCounter')
    except:
        return "N/A"


# Вместо переменной app.layout = html.Div([...])
# Используйте функцию:

def serve_layout():
    return html.Div([
        html.H1("Hello!!! How are you? I am fine!"),
        html.P([
            html.B("Visits: "),
            html.Span(str(get_visits())) # Теперь вызывается при каждом обновлении
        ]),
        html.Br(),

        
        html.Label('Hello. I am human. Huray! The data are from:'),
        dcc.RadioItems(
            options=[
                {'label': 'SQLight DB', 'value': 1},
                {'label': 'SQLight DB with SQLAlchemy', 'value': 2},
                {'label': 'PastgreSQL DB', 'value': 3},
                {'label': 'PostgreSQL DB with SQLAlchemy', 'value': 4},
                {'label': 'txt file', 'value': 5},
                {'label': 'CSV file', 'value': 6},
            ],
            value=1,
            id='radio-buttons-example',
        ),
        html.Div(dash_table.DataTable(id="my_table"), className="one column"),
    ], className="row")

# Присваиваем функцию приложению
app.layout = serve_layout

@app.callback(
    Output('my_table', 'data'),
    Input('radio-buttons-example', 'value')
)
def display_value(value):
    data=calculate_data(value) # list of lists
    df = pd.DataFrame(data)  #dataframe
    df1=df.to_dict('records') # dictionary
    return df1

if __name__ == '__main__':
    app.run(debug=True)

