import pandas as pd
import numpy as np 




def select_cat(
    df : pd.DataFrame,
    col_name : str
):
    '''
    selects categorical variables from df, returns as list
    '''
    
    df_grouped = df.groupby(col_name)
    groups = [group_df for i,group_df in df_grouped]
    return groups


def select_numeric(
        df : pd.DataFrame,
        col_name : str,
        min_val : float = float("-inf"),
        max_val : float = float("inf"),
        bins : int = None,
        
    ):
    '''
    Turns numeric into categorical via hist algo, returns ```select_cat```
    '''
    tmp_df = df[(df[col_name]>=min_val) & (df[col_name]<max_val)]
    new_col_name = col_name+"_bins_cat"
    if bins is None:
        bins = np.histogram_bin_edges(tmp_df[col_name],"fd")
    new_df = tmp_df.copy()
    bins_cat = pd.cut(new_df[col_name],bins)
    new_df[new_col_name] = bins_cat
    return select_cat(new_df,new_col_name)


