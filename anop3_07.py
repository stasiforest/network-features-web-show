import argparse
from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px
import sys

# Parser argumentów wiersza poleceń
parser = argparse.ArgumentParser(description="Dynamiczna aplikacja Dash do wizualizacji danych z pliku CSV.")
parser.add_argument("csv_file", type=str, help="Ścieżka do pliku CSV zawierającego dane.")
parser.add_argument("-p", "--columns", nargs=3, required=True, help="Nazwy trzech kolumn do wyświetlenia na wykresach.")
args = parser.parse_args()

# Sprawdzenie poprawności podanych argumentów
csv_file = args.csv_file
columns = args.columns

# Aplikacja Dash
app = Dash(__name__)

# Układ aplikacji
app.layout = html.Div([
    html.H1("Wykresy z różnymi kolorami"),
    dcc.Graph(id='graph-1'),
    dcc.Graph(id='graph-2'),
    dcc.Graph(id='graph-3'),
    dcc.Interval(
        id='interval-component',
        interval=2000,  # Odświeżanie co 2 sekundy
        n_intervals=0
    )
])

# Callback do aktualizacji wykresów
@app.callback(
    [Output('graph-1', 'figure'),
     Output('graph-2', 'figure'),
     Output('graph-3', 'figure')],
    [Input('interval-component', 'n_intervals')]
)
def update_graphs(n):
    try:
        # Odczyt danych z pliku CSV
        data = pd.read_csv(csv_file)

        # Sprawdzenie, czy podane kolumny istnieją w danych
        for col in columns:
            if col not in data.columns:
                raise ValueError(f"Kolumna '{col}' nie istnieje w pliku CSV.")

        # Tworzenie wykresów
        fig1 = px.line(
            data,
            x=data.columns[0],  # Timestamp w pierwszej kolumnie
            y=columns[0],
            title=f"Wykres dla {columns[0]}",
            line_shape="linear"
        ).update_traces(line_color='blue')

        fig2 = px.line(
            data,
            x=data.columns[0],
            y=columns[1],
            title=f"Wykres dla {columns[1]}",
            line_shape="spline"
        ).update_traces(line_color='red')

        fig3 = px.line(
            data,
            x=data.columns[0],
            y=columns[2],
            title=f"Wykres dla {columns[2]}",
            line_shape="linear"
        ).update_traces(line_color='green')

        return fig1, fig2, fig3

    except Exception as e:
        # Obsługa błędów
        empty_fig = px.line(title=f"Błąd: {e}")
        return empty_fig, empty_fig, empty_fig

if __name__ == '__main__':
    try:
        app.run_server(debug=True)
    except Exception as e:
        print(f"Błąd podczas uruchamiania aplikacji: {e}", file=sys.stderr)
        sys.exit(1)
