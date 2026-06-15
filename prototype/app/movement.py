

def detect_provider_movement(
    old_practice,
    new_practice,
    old_address,
    new_address
):

    practice_changed = (
        old_practice != new_practice
    )

    address_changed = (
        old_address != new_address
    )

    if practice_changed and address_changed:

        return {
            "movement_detected": True,
            "event": "PROVIDER_MOVED"
        }

    return {
        "movement_detected": False,
        "event": None
    }