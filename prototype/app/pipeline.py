import pandas as pd

from confidence import calculate_confidence
from audit import save_audit
from movement import detect_provider_movement
from duplicate_detector import find_duplicates

df = pd.read_csv("../data/providers.csv")

results = []

for _, row in df.iterrows():

    external_address = row["address"]
    external_phone = str(row["phone"])
    external_practice = row["practice"]

    if row["provider_id"] == "HL001":

        external_address = "250 Health Park Dr, Fort Myers, FL"
        external_phone = "2395559000"
        external_practice = "Florida Cardiology"

    change_detected = (
        external_address != row["address"]
        or external_phone != str(row["phone"])
        or external_practice != row["practice"]
    )

    if change_detected:

        confidence = calculate_confidence(
            [
                "NPI",
                "CMS",
                "PRACTICE_WEBSITE"
            ]
        )

        update = {
            "provider_id": row["provider_id"],
            "change_detected": True,
            "old_address": row["address"],
            "new_address": external_address,
            "old_phone": str(row["phone"]),
            "new_phone": external_phone,
            "old_practice": row["practice"],
            "new_practice": external_practice,
            "confidence": confidence,
            "action": (
                "AUTO_UPDATE"
                if confidence >= 0.90
                else "HUMAN_REVIEW"
            )
        }

        movement = detect_provider_movement(
            row["practice"],
            external_practice,
            row["address"],
            external_address
        )

        update["movement"] = movement

        save_audit(update)

        results.append(update)

print("\nRESULTS\n")

for r in results:
    print(r)

print("\nDUPLICATE CHECK\n")

duplicates = find_duplicates(df)

for d in duplicates:
    print(d)