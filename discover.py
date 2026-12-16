"""Resolve supported public video links without fetching or downloading media."""
from urllib.parse import urlsplit, urlencode

HOSTS = {"youtube.com":"youtube","www.youtube.com":"youtube","youtu.be":"youtube","m.youtube.com":"youtube","www.tiktok.com":"tiktok","tiktok.com":"tiktok","vm.tiktok.com":"tiktok","x.com":"x","www.x.com":"x","twitter.com":"x","www.twitter.com":"x"}

def resolve(value):
    if not isinstance(value, str) or len(value) > 2048 or any(ord(c)<32 or ord(c)==127 for c in value):
        raise ValueError("Invalid input")
    value = value.strip()
    if not value:
        raise ValueError("Invalid input")
    if "://" not in value:
        return {"kind":"search","links":{"youtube":"https://www.youtube.com/results?"+urlencode({"search_query":value}),"tiktok":"https://www.tiktok.com/search?"+urlencode({"q":value}),"x":"https://x.com/search?"+urlencode({"q":value})}}
    if "\\" in value or any(c.isspace() for c in value):
        raise ValueError("Ambiguous URL")
    u = urlsplit(value)
    if u.scheme != "https" or u.username is not None or u.password is not None or u.port not in (None,443) or u.hostname not in HOSTS:
        raise ValueError("Unsupported URL")
    return {"kind":"link","provider":HOSTS[u.hostname],"url":value}

if __name__ == "__main__":
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("query")
    print(json.dumps(resolve(p.parse_args().query),indent=2))
