"""Turn an explicit role search into a short list of public job links."""
import json
import os
import sys
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen


def shortlist(role, source):
    role = role.strip()
    if not role:
        return "Please enter a job title."
    params = {"title": role, "limit": 3}
    headers = {}
    path = "demo/jobs"
    if source == "Account (uses credits)":
        key = os.getenv("THEJOBSAPI_KEY")
        if not key:
            return "Set THEJOBSAPI_KEY for Espanso or choose the daily US sample."
        headers["Authorization"] = "Bearer " + key
        params["country"] = os.getenv("THEJOBSAPI_COUNTRY", "US")
        path = "jobs"
    elif source != "Daily US sample":
        return "Please choose a job source."
    request = Request("https://api.thejobsapi.com/v1/" + path + "?" + urlencode(params), headers=headers)
    with urlopen(request, timeout=10) as response:
        jobs = json.load(response)["jobs"]
    entries = {}
    for job in jobs:
        link = job.get("url") or ""
        parts = urlsplit(link)
        if parts.scheme != "https" or not parts.hostname or any(c.isspace() for c in link):
            continue
        places = job.get("locations") or [{}]
        fields = (job.get("title"), job.get("organization"), places[0].get("label"))
        entries[link] = " · ".join(" ".join(field.split()) for field in fields if field)
    if not entries:
        return "No matches today. Try a shorter job title."
    return "\n\n".join(f"{label}\n{link}" for link, label in entries.items())


if __name__ == "__main__":
    try:
        print(shortlist(sys.argv[1], sys.argv[2]))
    except (OSError, ValueError, KeyError, TypeError):
        print("Couldn’t load jobs. Check your connection and selected source.")
