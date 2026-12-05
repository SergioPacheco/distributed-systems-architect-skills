def charge(request_id, charged):
    # Local single-process fixture semantics; not provider exactly-once billing.
    if request_id not in charged:
        charged.append(request_id)
    return len(charged)
