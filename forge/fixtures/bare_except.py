def swallow(fn):
    try:
        return fn()
    except:
        return None
