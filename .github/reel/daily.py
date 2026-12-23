#!/usr/bin/env python3
"""Bleeding Ink: post one poem a day to Instagram as a Reel and a Story.

    python3 .github/reel/daily.py               # the daily run
    python3 .github/reel/daily.py --slug eye    # post a particular poem
    python3 .github/reel/daily.py --dry-run     # make the reel and caption only, post nothing

Order: poems go out in the order of poems.py; once every poem has been posted,
the round starts again. A poem added to poems.py joins the current round.

Needs the repository secret IG_TOKEN (see .github/reel/README.md); IG_USER_ID is optional.
Without them it only makes the reel and says so.
"""
import argparse, datetime, re, hashlib, json, os, pathlib, subprocess, sys, time, urllib.parse, urllib.request, urllib.error

sys.dont_write_bytecode = True
REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
import poems  # noqa: E402

SITE = 'https://durga.pedagopu.com'
# New Meta apps use "Instagram API with Unified login", served from graph.facebook.com.
API = 'https://{}/{}'.format(os.environ.get('IG_API_HOST') or 'graph.facebook.com',
                             os.environ.get('IG_API_VERSION') or 'v26.0')
REELS = REPO / 'reels'
STATE = REELS / 'state.json'
STORY_MAX = 59  # seconds; longer reels get a still picture as their Story
HERE = pathlib.Path(__file__).resolve().parent


def log(*a):
    print(*a, flush=True)


def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {'round': [], 'made': {}, 'posted': []}


def save_state(st):
    REELS.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1) + '\n')


def version(p):
    """Changes whenever the poem or the reel design changes, so the reel is made again."""
    h = hashlib.sha1()
    for k in ('title', 'sub', 'text', 'lang'):
        h.update(str(p.get(k, '')).encode())
    for f in ('make_reel.py',):
        h.update((HERE / f).read_bytes())
    for f in ('scenes.js', 'vignette.js'):
        h.update((REPO / f).read_bytes())
    return h.hexdigest()[:8]


def pick(st, slug=None):
    slugs = [p['slug'] for p in poems.POEMS]
    if slug:
        return slug
    st['round'] = [s for s in st['round'] if s in slugs]
    left = [s for s in slugs if s not in st['round']]
    if not left:
        st['round'] = []
        left = slugs
    return left[0]


def plain(line):
    return line[1:] if line.startswith('_') else line


def caption(p):
    title = p['title'] + (f" — {p['sub']}" if p.get('sub') else '')
    first = []
    for ln in p['text'].strip('\n').split('\n'):
        if not ln.strip():
            break
        first.append(plain(ln))
    tags = ('#telugupoetry #telugu #తెలుగు #తెలుగుకవిత్వం #కవిత' if p['lang'] == 'te'
            else '#poetry #poem #englishpoetry #indianpoetry #poetsofinstagram')
    return (f"{title}\n\n" + '\n'.join(first) + "\n…\n\n"
            f"Read the full poem → durga.pedagopu.com (link in bio)\n\n"
            f"— Durga Sankar Pedagopu\n\n{tags} #bleedingink #durgapedagopu")


def make(p, ver):
    mp4 = REELS / f"{p['slug']}-{ver}.mp4"
    jpg = REELS / f"{p['slug']}-{ver}.jpg"
    if mp4.exists() and jpg.exists():
        meta = json.loads((REELS / f"{p['slug']}-{ver}.json").read_text())
        return mp4, jpg, meta['seconds']
    for old in REELS.glob(f"{p['slug']}-*.*"):
        if re.fullmatch(re.escape(p['slug']) + r'-[0-9a-f]{8}', old.stem):
            old.unlink()
    log(f"Making the reel for {p['slug']} …")
    out = subprocess.run([sys.executable, str(HERE / 'make_reel.py'), str(REPO), p['slug'], str(mp4), str(jpg)],
                         check=True, capture_output=True, text=True).stdout
    secs = json.loads(out.strip().splitlines()[-1])['seconds']
    (REELS / f"{p['slug']}-{ver}.json").write_text(json.dumps({'seconds': secs}) + '\n')
    return mp4, jpg, secs


def git(*a):
    subprocess.run(['git', '-C', str(REPO), *a], check=True)


def push(msg):
    git('add', 'reels')
    if subprocess.run(['git', '-C', str(REPO), 'diff', '--cached', '--quiet']).returncode == 0:
        return
    git('commit', '-m', msg)
    for _ in range(3):
        if subprocess.run(['git', '-C', str(REPO), 'pull', '--rebase', '--quiet']).returncode == 0 and \
           subprocess.run(['git', '-C', str(REPO), 'push', '--quiet']).returncode == 0:
            return
        time.sleep(5)
    sys.exit('Could not push the reel to GitHub.')


def wait_public(url, size, minutes=15):
    """GitHub Pages takes a minute or two to publish a new file."""
    end = time.time() + minutes * 60
    while time.time() < end:
        try:
            req = urllib.request.Request(url, method='HEAD')
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status == 200 and int(r.headers.get('Content-Length', size)) == size:
                    return
        except urllib.error.URLError:
            pass
        time.sleep(20)
    sys.exit(f'{url} did not appear on the site within {minutes} minutes.')


def call(method, path, **params):
    params['access_token'] = os.environ['IG_TOKEN']
    data = urllib.parse.urlencode(params).encode()
    url = f'{API}/{path}'
    if method == 'GET':
        req = urllib.request.Request(url + '?' + data.decode())
    else:
        req = urllib.request.Request(url, data=data, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read()).get('error', {})
            msg = f"{err.get('type', '')} {err.get('code', '')}: {err.get('message', '')}"
        except Exception:
            msg = str(e)
        sys.exit(f'Instagram refused the request ({path.split("/")[-1]}): {msg}')


def account_id():
    """IG_USER_ID if set; otherwise ask Meta which Instagram account the key belongs to."""
    if os.environ.get('IG_USER_ID'):
        return os.environ['IG_USER_ID']
    accts = call('GET', 'me/assigned_instagram_accounts', fields='id,username').get('data', [])
    if not accts:
        sys.exit('The key is not connected to any Instagram account. Redo step 5 of the setup.')
    log(f"Posting as @{accts[0].get('username')}")
    os.environ['IG_USER_ID'] = accts[0]['id']
    return accts[0]['id']


def publish(kind, **media):
    uid = account_id()
    cid = call('POST', f'{uid}/media', media_type=kind, **media)['id']
    for _ in range(60):  # up to 10 minutes for Instagram to process the video
        st = call('GET', cid, fields='status_code,status')
        if st.get('status_code') == 'FINISHED':
            break
        if st.get('status_code') in ('ERROR', 'EXPIRED'):
            sys.exit(f"Instagram could not process the {kind.lower()}: {st.get('status', '')}")
        time.sleep(10)
    else:
        sys.exit(f'Instagram was still processing the {kind.lower()} after 10 minutes.')
    return call('POST', f'{uid}/media_publish', creation_id=cid)['id']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--slug')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--no-git', action='store_true', help='do not commit or push (for trying it out locally)')
    a = ap.parse_args()

    st = load_state()
    slug = pick(st, a.slug)
    p = next(x for x in poems.POEMS if x['slug'] == slug)
    ver = version(p)
    mp4, jpg, secs = make(p, ver)
    st['made'][slug] = ver
    cap = caption(p)
    log(f'Poem: {slug} ({secs:.0f} s)\n--- caption ---\n{cap}\n---------------')
    summary = os.environ.get('GITHUB_STEP_SUMMARY')

    have_keys = bool(os.environ.get('IG_TOKEN'))
    if a.dry_run or not have_keys:
        if not have_keys and not a.dry_run:
            log('The IG_TOKEN secret is not set yet, so nothing was posted. See .github/reel/README.md.')
        if summary:
            pathlib.Path(summary).write_text(f'Made the reel for **{slug}**; nothing was posted.\n')
        return

    save_state(st)
    if not a.no_git:
        push(f'Reel for {slug}')
    url = f'{SITE}/reels/{mp4.name}'
    wait_public(url, mp4.stat().st_size)

    reel_id = publish('REELS', video_url=url, caption=cap, share_to_feed='true', thumb_offset='2500')
    log(f'Reel posted: {reel_id}')
    entry = {'date': datetime.date.today().isoformat(), 'slug': slug, 'reel': reel_id}
    st['round'].append(slug)
    st['posted'].append(entry)
    save_state(st)

    story_error = None
    try:  # the Reel is already up; a Story problem should not undo that
        if secs <= STORY_MAX:
            entry['story'] = publish('STORIES', video_url=url)
        else:
            img = f'{SITE}/reels/{jpg.name}'
            wait_public(img, jpg.stat().st_size)
            entry['story'] = publish('STORIES', image_url=img)
        log(f"Story posted: {entry['story']}")
    except SystemExit as e:
        story_error = str(e)
        log(f'The Reel was posted, but the Story was not: {story_error}')
    save_state(st)
    if not a.no_git:
        push(f'Posted {slug} to Instagram')
    if summary:
        pathlib.Path(summary).write_text(f'Posted **{slug}** to Instagram as a Reel' +
                                         (f' (Story failed: {story_error})' if story_error else ' and a Story') + '.\n')
    if story_error:
        sys.exit(1)


if __name__ == '__main__':
    main()
