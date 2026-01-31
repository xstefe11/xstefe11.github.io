import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd
from data_fns import select_cat, select_numeric
from viz_fns import viz_clusters, viz_hist, viz_scatter, viz_heatmap, viz_summary
from filters_layout import create_filters_layout


# Load data
df = pd.read_csv(
    "data/spotify_churn_dataset.csv"
)

app = dash.Dash(__name__)
app.layout = html.Div(
    style={"width": "80%", "margin": "auto", "fontFamily": "Poppins",},
    children=[
        html.H1("Spotify Churn Dashboard", style={"textAlign": "left"}),
        html.Br(),

        create_filters_layout(df),
        html.Div(
            style={"display": "flex", "gap": "20px"},
            children=[
                dcc.Graph(id="treemap_plot", style={"flex": 2}),
                dcc.Graph(id="churned_pie_chart", style={"flex": 1}),
               
            ],
        ),

        html.Br(),
        dcc.Graph(id="bar_plot"),
        dcc.Graph(id="bar_plot2"),

        html.Br(),

        # Summary table
        dcc.Graph(id="summary_table"),

        html.Br(),

        # Plots
        html.Div(
            style={"display": "flex", "gap": "20px"},
            children=[
                dcc.RadioItems(
                    id="scatter_y",
                    labelStyle = {"display": "inline-block", "margin-right": "10px"},
                    options=[{"label": col, "value": col} for col in ["age", "songs_played_per_day", "ads_listened_per_week", "listening_time"]],
                    value="songs_played_per_day",
                    style={"flex": 1},
                ),
                dcc.Graph(id="scatter_plot", style={"flex": 2}),
                html.Div(
                    style={"display": "flex", "flex": 0.5, "flex-direction": "column", "gap": "20px"},
                    children=[
                    dcc.Dropdown(
                        id="heatmap_x",
                        placeholder="Select heatmap X",
                        options=[{"label": c, "value": c} for c in df.select_dtypes(include=['object', 'category']).columns],
                        clearable=True,
                        style={"flex": 1},
                    ),
                    dcc.Dropdown(
                        id="heatmap_y",
                        placeholder="Select heatmap Y",
                        options=[{"label": c, "value": c} for c in df.select_dtypes(include=['object', 'category']).columns],
                        clearable=True,
                        style={"flex": 1},
                    ),
                    ]
                ),
                dcc.Graph(id="heatmap_plot", style={"flex": 2}),
            ],
        ),
    ],
)


@app.callback(
    Output("bar_plot", "figure"),
    Output("churned_pie_chart", "figure"),
    Output("bar_plot2", "figure"),
    Output("scatter_plot", "figure"),
    Output("heatmap_plot", "figure"),
    Output("summary_table", "figure"),
    Output("treemap_plot", "figure"),
    Input("country_dropdown", "value"),
    Input("subscription_dropdown", "value"),
    Input("churned_dropdown", "value"),
    Input("gender", "value"),
    Input("age_slider", "value"),
    Input("b_slider", "value"),
    Input("ads_slider", "value"),
    Input("device_type", "value"),
    Input("heatmap_x", "value"),
    Input("heatmap_y", "value"),
    Input("scatter_y", "value"),
 )


def update_plots(country, subscription, is_churned, gender, age_range, b_range, ads_slider,device_type, heatmap_x, heatmap_y, scatter_y):
    min_age, max_age = age_range
    b_min, b_max = b_range
    add_min, add_max = ads_slider

    b_col = "songs_played_per_day"
    add_col = "ads_listened_per_week"

    # Build filter mask
    mask = pd.Series([True] * len(df), index=df.index)
    if country:
        mask &= (df["country"] == country)
    if subscription:
        mask &= (df["subscription_type"] == subscription)
    if device_type:
        mask &= (df["device_type"] == device_type)
    if is_churned is not None:
        mask &= (df["is_churned"] == is_churned)
    if gender:
        mask &= (df["gender"] == gender)
    mask &= (df["age"] >= min_age) & (df["age"] <= max_age) & (df[b_col] >= b_min) & (df[b_col] <= b_max) & (df[add_col] >= add_min) & (df[add_col] <= add_max)

    filtered = df[mask]


    #viz_hist for age if is_churned specified, else histogram of all
    if is_churned is not None:
        hist_true, hist_false = viz_hist(filtered, "age", "is_churned")
        hist_true.update_traces(marker_color='#1DB954')  # Green bars churned
        hist_false.update_traces(marker_color='#535353') # Dark gray not-churned

        fig_big = hist_true if is_churned == 1 else hist_false
    else:
        fig_big = px.histogram(filtered, x="age", title="Age distribution (all)")

    # Pie chart for gender groups
    gender_groups = select_cat(filtered, "gender")
    pies = viz_clusters(gender_groups, "is_churned")
    if pies:
        fig_small_1 = pies[0]
        fig_small_1.update_layout(title="Churned - Gender")
    else:
        fig_small_1 = px.pie(names=["no data"], values=[1], title="Gender (no data)")

    #listening_time histogram using viz_hist if is_churned specified, else all
    if is_churned is not None:
        lt_true, lt_false = viz_hist(filtered, "listening_time", "is_churned")
        fig_small_2 = lt_true if is_churned == 1 else lt_false
    else:
        fig_small_2 = px.histogram(filtered, x="listening_time", title="Listening time (all)", labels={'listening_time': 'Listening Time (minutes per day)'})
        fig_small_2.update_traces(marker_color='#1DB954')  # Green bars for all data
   
   # Scatter plot 
    fig_scatter = viz_scatter(filtered, "listening_time", scatter_y)
    fig_scatter.update_traces( marker=dict(
        color= "#1DB954",
        size= 3,

    )
    )

    
    # Heatmap
    
    if heatmap_x and heatmap_y:
        fig_heatmap, _, _ = viz_heatmap(filtered, heatmap_x, heatmap_y, "is_churned")
    else:
        fig_heatmap = px.imshow([[0]], title="Select heatmap columns")
    fig_heatmap.update_layout(coloraxis_colorbar=dict(title="Value"),
                  coloraxis=dict(colorscale='aggrnyl'))

    # Summary table

    summary_title = f"Statistics - Age {min_age}-{max_age}, {len(filtered):,} users"
    if country: summary_title += f", {country}"
    if subscription: summary_title += f", {subscription}" 
    if gender: summary_title += f", {gender}"
    if is_churned is not None: summary_title += f", {'Churned' if is_churned else 'Retained'}"

    fig_summary = viz_summary(filtered,'age', "is_churned")
    fig_summary.update_layout(title=summary_title) 
    fig_summary.update_traces(
    header=dict(
        fill_color="#2a2a2a",
        font=dict(color="#ffffff", size=14 , family="Poppins, sans-serif",
    ),
        align="left"
    ),
    cells=dict(
        fill_color="#1a1a1a",
        font=dict(color="#ffffff", size=13, family="Poppins, sans-serif",
    ),
        align="left",
        height=28
    )
    
)



    country_counts = filtered['country'].value_counts().reset_index()
    if country_counts.empty:
        fig_treemap = px.treemap(
        names=["No data"],
        values=[1],
        title="No users match the selected filters"
    )
    else:
        country_counts.columns = ['country', 'count']
        country_counts['count'] = country_counts['count'].astype(int)    
        fig_treemap = px.treemap(
            country_counts,
            path=['country'],
            color='count',
            values = 'count',
            color_continuous_scale='aggrnyl',
            title="Click country to filter (size = user count)",
            hover_data={'count': ':,'}
        )
        fig_treemap.update_traces(textinfo="label+value")


    for fig in (fig_big, fig_small_1, fig_small_2, fig_scatter, fig_heatmap, fig_summary, fig_treemap):
        fig.update_layout(
        template="plotly_dark",    
        )

    return fig_big, fig_small_1, fig_small_2, fig_scatter, fig_heatmap, fig_summary, fig_treemap

if __name__ == "__main__":
    app.run(debug=True)
