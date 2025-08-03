import dash
from dash import dcc, html
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd

# Load data
metrics = pd.read_csv("data/metrics.csv", parse_dates=["Date"])
geo = pd.read_csv("data/geo.csv")
feedback = pd.read_csv("data/feedback.csv")

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H1("Public Archaeology Engagement Dashboard"), width=12)
    ], className="mb-4"),
    dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardHeader("Total Visitors"),
            dbc.CardBody(html.H3(f"{metrics['Visitors'].sum():,}"))
        ], color="primary", inverse=True), width=3),
        dbc.Col(dbc.Card([
            dbc.CardHeader("Social Media Engagement"),
            dbc.CardBody(html.H3(f"{metrics['SocialMedia'].sum():,}"))
        ], color="info", inverse=True), width=3),
        dbc.Col(dbc.Card([
            dbc.CardHeader("Event Engagement"),
            dbc.CardBody(html.H3(f"{metrics['Engagement'].sum():,}"))
        ], color="success", inverse=True), width=3),
        dbc.Col(dbc.Card([
            dbc.CardHeader("Avg Feedback Score"),
            dbc.CardBody(html.H3(f"{feedback[['Interest','KnowledgeGain','Satisfaction','Recommendation']].mean().mean():.1f} / 5"))
        ], color="warning", inverse=True), width=3)
    ], className="mb-4"),
    dbc.Row([
        dbc.Col(dcc.Graph(
            figure=px.line(metrics, x="Date", y=["Engagement", "SocialMedia", "Visitors"],
                           title="Engagement Over Time", markers=True)
        ), width=12)
    ], className="mb-4"),
    dbc.Row([
        dbc.Col(dcc.Graph(
            figure=px.scatter_mapbox(
                geo,
                lat="Latitude", lon="Longitude", size="Attendees",
                hover_name="City", zoom=3,
                mapbox_style="open-street-map",
                title="Public Engagement by Location"
            )
        ), width=12)
    ], className="mb-4"),
    dbc.Row([
        dbc.Col(dcc.Graph(
            figure=px.bar(
                feedback.mean(numeric_only=True).reset_index(),
                x="index", y=0,
                labels={"index": "Category", "0": "Avg Score"},
                title="Feedback Summary"
            )
        ), width=12)
    ])
], fluid=True)

if __name__ == '__main__':
    app.run_server(debug=True, host="0.0.0.0", port=7860)
