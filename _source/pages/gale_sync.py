"""Guardians has its own address, so its folder carries its own copy of everything the site shares."""
import os, shutil
R = 'site/'
G = R + 'book 1/assets/'
FILES = ['site.css', 'site.js', 'book.css', 'book.js', 'grain.webp', 'icon.svg', 'icon-180.png']
FONTS = ['display', 'text', 'text-i', 'sofia', 'sofia-i', 'caslon-i', 'caslon', 'tiro-d']


def sync():
    os.makedirs(G + 'fonts', exist_ok=True)
    for f in FILES + ['fonts/%s.woff2' % x for x in FONTS]:
        if os.path.exists(R + 'assets/' + f):
            shutil.copyfile(R + 'assets/' + f, G + f)
        else:
            print('  not there yet:', f)
