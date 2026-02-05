def transform_comments(df):
    if df.empty:
        return df

    df = df[["postId", "id", "email"]]
    return df
