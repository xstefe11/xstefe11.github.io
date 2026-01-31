import dash
from dash import dcc, html

def create_filters_layout(df):
    return html.Div([
        # Sliders row
        html.Div(
            style={"display": "flex", "gap": "20px"},
            children=[
                html.Div(
                    style={"flex": 1},
                    children=[
                        html.Label("Age Range"),
                        dcc.RangeSlider(
                            min=df["age"].min(),
                            max=df["age"].max(),
                            step=0.1,
                            value=[df["age"].min(), df["age"].max()],
                            id="age_slider",
                            marks=None,
                            tooltip={"placement": "bottom", "always_visible": True},
                        )
                    ],
                ),
                html.Div(
                    style={"flex": 1},
                    children=[
                        html.Label("Songs Played per Day"),
                        dcc.RangeSlider(
                            min=df["songs_played_per_day"].min(),
                            max=df["songs_played_per_day"].max(),
                            step=0.1,
                            value=[df["songs_played_per_day"].min(), df["songs_played_per_day"].max()],
                            id="b_slider",
                            marks=None,
                            tooltip={"placement": "bottom", "always_visible": True},
                        )
                    ],
                ),
                html.Div(
                    style={"flex": 1},
                    children=[
                        html.Label("Ads Listened per Week"),
                        dcc.RangeSlider(
                            min=df["ads_listened_per_week"].min(),
                            max=df["ads_listened_per_week"].max(),
                            step=0.1,
                            value=[df["ads_listened_per_week"].min(), df["ads_listened_per_week"].max()],
                            id="ads_slider",
                            marks=None,
                            tooltip={"placement": "bottom", "always_visible": True},
                        )
                    ],
                ),
            ],
        ),

        html.Br(),

        # Dropdowns row
        html.Div(
            style={"display": "flex", "gap": "20px"},
            children=[
                dcc.Dropdown(
                    id="country_dropdown",
                    placeholder="Select country",
                    options=[{"label": c, "value": c} for c in df["country"].unique()],
                    clearable=True,
                    style={"flex": 1},
                ),
                dcc.Dropdown(
                    id="subscription_dropdown",
                    placeholder="Subscription type",
                    options=[{"label": s, "value": s} for s in df["subscription_type"].unique()],
                    clearable=True,
                    style={"flex": 1},
                ),
                dcc.Dropdown(
                    id="churned_dropdown",
                    placeholder="Churned?",
                    options=[
                        {"label": "Churned", "value": 1},
                        {"label": "Not churned", "value": 0},
                    ],
                    clearable=True,
                    style={"flex": 1},
                ),
                dcc.Dropdown(
                    id="gender",
                    placeholder="Gender",
                    options=[{"label": g, "value": g} for g in df["gender"].unique()],
                    clearable=True,
                    style={"flex": 1},
                ),
                dcc.Dropdown(
                    id="device_type",
                    placeholder="Device type",
                    options=[{"label": d, "value": d} for d in df["device_type"].unique()],
                    clearable=True,
                    style={"flex": 1},
                ),
                
            ],
        ),
        html.Br(),
    ])
