def charge(request_id, charged):
    # Synthetic defect fixture.
    charged.append(request_id)
    return len(charged)
