import plotly.express as px
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from data_fns import select_cat, select_numeric



def viz_hist(
        df : pd.DataFrame,
        col_name : str,
        target_col_name : str
):
    '''
    returns 2 px histograms of ```target_col_name``` 
    '''
    df_true = df[df[target_col_name]==1]
    df_false = df[df[target_col_name]==0]

    fig_true = px.histogram(df_true,x=col_name)
    fig_false = px.histogram(df_false,x=col_name)

    return fig_true,fig_false



def viz_clusters(
        df_list : list[pd.DataFrame],
        target_col_name : str
):
    '''
    Returns list of pie charts which correspond to each category in df_list
    '''
    pie_list = []
    for df in df_list:
        df_len = df.shape[0]
        n_churned = df[target_col_name].sum()
        n_not_churned = df_len-n_churned
        color_discrete_sequence=['#1DB954',"#625e5e",]
        tmp_pie = px.pie(values=[n_churned,n_not_churned],names=["n_churned","n_not_churned"],color_discrete_sequence=color_discrete_sequence)
        pie_list.append(tmp_pie)
    return pie_list



def viz_heatmap(
        df : pd.DataFrame,
        x_col : str,
        y_col : str,
        target_col_name : str
):
    '''
    heatmap of ```target_col_name``` freqs in ```df.groupby([x_col,y_col])```
    returns the heatmap and names of xs and ys
    '''
    df_heat = df.groupby([x_col,y_col]).apply(lambda x : x[target_col_name].sum()/x.shape[0])
    df_heat = df_heat.reset_index(name="freqs")
    xs_names = df_heat[x_col].unique()
    ys_names = df_heat[y_col].unique()
    vals = df_heat["freqs"].to_numpy().reshape((len(xs_names),len(ys_names)))
    heatmap = px.imshow(vals, x=ys_names, y=xs_names, title=f"Churn Frequency Heatmap: {x_col} vs {y_col}")
    return heatmap,xs_names,ys_names



def viz_summary(
        df : pd.DataFrame,
        col_name : str,
        target_col_name : str
):
    '''
    gets summary statistics and transforms into px figure
    '''
    summary_series = df[col_name].describe()
    n_churned = df[target_col_name].sum()
    freq_churned = (n_churned/df.shape[0])
    summary_series["freq_churned"] = freq_churned
    summary_series["n_churned"] = n_churned
    
    header = dict(
        values=["Statistic","Value"])
    
    cells = dict(
        values=[
        summary_series.index.to_list(),
        summary_series.values])

    summary_fig = go.Figure(data=[go.Table(
        header=header,
        cells=cells
    )])
    return summary_fig


def viz_scatter(
        df : pd.DataFrame,
        col_x : str,
        col_y : str,
):
    '''
    Returns a scatter plot
    '''
    s = px.scatter(df, x=col_x, y=col_y, title=f"Scatter: {col_x} vs {col_y}")
    s.update_layout(height=500)
    return s


