"""Checks that every remote photo used by the site loads. Run: python3 tools/check_images.py"""
import glob, html, os, re, urllib.request

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
photos = {}
for page in glob.glob(os.path.join(root, '*.html')):
    text = html.unescape(open(page, encoding='utf-8').read())
    for url, photo in re.findall(r'(https://images\.unsplash\.com/(photo-[\w-]+)[^\s"]*)', text):
        photos.setdefault(photo, url)
failed = []
for photo, url in sorted(photos.items()):
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=20) as response:
            if not response.headers.get_content_type().startswith('image/'):
                raise ValueError('not an image')
        print('OK    ', photo)
    except Exception as error:
        failed.append(photo)
        print('FAILED', photo, error)
print(f'\n{len(photos) - len(failed)} of {len(photos)} photos loaded.')
raise SystemExit(1 if failed else 0)
