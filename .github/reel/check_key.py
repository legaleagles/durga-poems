#!/usr/bin/env python3
"""Weekly check that the Instagram key still works. If it has stopped working,
this run fails, and GitHub emails you so you can make a new key (README.md, step 5)."""
import json, os, sys, urllib.parse, urllib.request, urllib.error

tok, uid = os.environ.get('IG_TOKEN'), os.environ.get('IG_USER_ID')
if not tok:
    print('IG_TOKEN is not set yet; nothing to check.')
    sys.exit(0)
api = 'https://{}/{}'.format(os.environ.get('IG_API_HOST') or 'graph.facebook.com',
                             os.environ.get('IG_API_VERSION') or 'v26.0')
q = urllib.parse.urlencode({'fields': 'id,username', 'access_token': tok})
path = uid if uid else 'me/assigned_instagram_accounts'
try:
    with urllib.request.urlopen(f'{api}/{path}?{q}', timeout=60) as r:
        res = json.loads(r.read())
    res = res if uid else (res.get('data') or [{}])[0]
    if not res.get('username'):
        sys.exit('The key works but is not connected to an Instagram account. Redo step 5 of .github/reel/README.md.')
    print(f"The Instagram key works for @{res['username']}.")
except urllib.error.HTTPError as e:
    try:
        msg = json.loads(e.read()).get('error', {}).get('message', '')
    except Exception:
        msg = str(e)
    sys.exit(f'The Instagram key no longer works: {msg}\n'
             'Make a new one (step 5 of .github/reel/README.md) and save it as the IG_TOKEN secret.')
