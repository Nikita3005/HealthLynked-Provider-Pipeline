from rapidfuzz import fuzz

def find_duplicates(df):

    duplicates = []

    for i in range(len(df)):
        for j in range(i + 1, len(df)):

            name_score = fuzz.token_sort_ratio(
                str(df.iloc[i]["name"]),
                str(df.iloc[j]["name"])
            )

            if name_score > 85:

                duplicates.append(
                    {
                        "record_1":
                            df.iloc[i]["provider_id"],
                        "record_2":
                            df.iloc[j]["provider_id"],
                        "similarity":
                            round(name_score, 2)
                    }
                )

    return duplicates