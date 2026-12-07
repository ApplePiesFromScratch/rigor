def tangled(rows):
    for r in rows:
        if r:
            for c in r:
                if c:
                    while c:
                        if c > 1:
                            c -= 1
    return rows
