def add_family_features(df):
    df = df.copy()
    df["family_size"] = df["sibsp"] + df["parch"] + 1
    df["is_alone"] = (df["family_size"] == 1).astype(int)
    return df


def add_deck_feature(df):
    df = df.copy()
    df["has_deck"] = df["deck"].notna().astype(int)
    return df


def encode_sex(df):
    df = df.copy()
    df["sex_encoded"] = df["sex"].map({"male": 0, "female": 1})
    return df
