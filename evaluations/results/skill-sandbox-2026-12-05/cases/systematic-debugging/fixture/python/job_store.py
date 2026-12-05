def charge(request_id, charged):
    # Deduplicate the supplied sequential in-memory fixture.
    if request_id not in charged:
        charged.append(request_id)
    return len(charged)
