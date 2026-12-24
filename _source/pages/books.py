"""Build the four book pages from their templates: shared nav, footer, questions, structured data."""
import json, os, re, sys
B = 'work/build/'
R = 'site/'
sys.path.insert(0, B)
U = 'https://siddhantkumar.in/'
home = open(B + 'home.html', encoding='utf-8').read()
FOOT = re.search(r'(?s)<footer class="foot".*?</footer>', home).group(0)


def foot(up):
    return re.sub(r'href="(?!https?:|mailto:)([^"]*)"', lambda m: 'href="' + (up + m.group(1)) + '"', FOOT)


def nav(up, here='Books'):
    L = [('#accolades', 'Accolades'), ('#letters', 'Letters'), ('#books', 'Books'), ('projects/rescueweaver.html', 'RescueWeaver'), ('#ventures', 'Ventures'), ('contact/', 'Contact')]
    return '<nav aria-label="Main">' + ''.join('<a href="%s%s"%s>%s</a>' % (up, h, ' aria-current="true"' if t == here else '', t) for h, t in L) + '</nav>'


PERSON = {"@type": "Person", "@id": U + "#person", "name": "Siddhant Kumar", "url": U}
MAIL = 'sid@siddhantkumar.in'

FAQ = {
    'varunah': [
        ("What is this book about?", "It is a collection of 76 poems in honour of the Indian Navy: the sailors, the ships, the operations and the families who keep the other half of every voyage. The poems travel from sea power before the Navy, through Independence and the war of 1971, to the ships India built and the rescues carried out across the Indian Ocean."),
        ("Why seventy-six poems?", "The service took the name Indian Navy on 26 January 1950, and 2026 marks seventy-six completed years under that name. There is one poem for each of them."),
        ("What does the title mean?", "शं नो वरुणः (Sham No Varunah) is the motto of the Indian Navy, from the Taittiriya Upanishad: “May the Lord of the Sea be gracious unto us.”"),
        ("How is it different from Guardians in the Gale?", "Guardians in the Gale honours the Indian Armed Forces more broadly. Sham No Varunah turns to the sea and is dedicated entirely to the Indian Navy."),
        ("Where can I get a copy?", "The book is with the publisher and not on sale yet. For availability, readings, or school and organisational enquiries, write to sid@siddhantkumar.in."),
    ],
    'sky': [
        ("What is this book about?", "It is a collection of 94 poems dedicated to the men and women of the Indian Air Force. Historical portraits, operations, aircraft and everyday service become starting points for reflection."),
        ("How is it different from Guardians in the Gale?", "Guardians in the Gale honours the Indian Armed Forces more broadly in 21 poems. This collection focuses on the Indian Air Force across 94 poems in five parts."),
        ("Do I need to know aviation history?", "No. The poems come with short explanatory notes, and the collection has a glossary. You can come to it through the stories, the history or the poetry."),
        ("Is this an official Air Force publication?", "No. It is an independent poetic tribute based on publicly available sources. The views and any errors are the author’s own."),
        ("Where can I get a copy?", "The book is with the publisher and not on sale yet. For availability, readings, or school and organisational enquiries, write to sid@siddhantkumar.in."),
    ],
    'armies': [
        ("Is this a retelling of the Bhagavad Gita?", "No. The Gita supplies the central image and a question that keeps coming back. The book also draws on the Mahabharata, the Ramayana, military history, Greek and Roman stories, other traditions and modern psychology."),
        ("Will it tell me what to do?", "No. The last chapter gathers the book’s answers in one place and then leaves the choice with you. Most chapters end with questions, and you are free to argue with all of it."),
        ("Are the stories true?", "The book tells you which is which: history, scripture, later retelling or popular legend. Where a fact is uncertain it says so, and there are notes and sources for every chapter at the back."),
        ("How should I read it?", "In order, if you can, because later ideas build on earlier ones. Each chapter opens with a story, so it can also start a conversation on its own."),
        ("Who is it written for?", "Readers from about twelve years old to adults. Some chapters deal with wars, massacres, imprisonment and death, without graphic detail. Younger readers may want to talk those over with a parent or teacher."),
        ("Can I buy it?", "Not yet. The manuscript is a draft, dated October 2026. To hear when it is out, or to ask about readings and school visits, write to sid@siddhantkumar.in."),
    ],
}
FAQ['gale'] = [
    ("What is Guardians in the Gale about?", "It is a collection of 21 poems about the quiet, unseen side of war. They honour the Indian Armed Forces, the people who serve in secret, and the families who wait at home."),
    ("Are the poems about real events?", "Many are tied to real chapters of Indian military history: the 1967 clash at Nathu La, the war of 1971, Kargil, Operation Parakram and 26/11. The voices in them are imagined."),
    ("What records has the book received?", "It is an India Book of Records 2027 record holder, and it was launched by Shri Pushkar Singh Dhami, Chief Minister of Uttarakhand."),
    ("Is it for younger readers too?", "Yes. The poems are short and clear, and each one has a note that explains who is speaking and what was happening. They deal with loss, without graphic detail."),
    ("Where can I buy it?", "The paperback is on Amazon India, ISBN 9367395213. For readings, or for school and organisational enquiries, write to sid@siddhantkumar.in."),
]
BOOK = {
    'gale': dict(tpl='gale.html', out='book 1/index.html', up='https://siddhantkumar.in/', path='https://guardians.siddhantkumar.in/', cover='book 1/assets/book-cover.jpg', image='https://guardians.siddhantkumar.in/assets/book-cover.jpg', name='Guardians in the Gale: The Unsung Breath of Heroes', short='Guardians in the Gale', sub='The Unsung Breath of Heroes', genre=['Poetry', 'Military poetry'],
                 desc='Twenty-one poems about the lives of soldiers, spies and their families, from Nathu La in 1967 and the war of 1971 to Kargil, the Navy’s MARCOS, the Air Force’s Garuds and a mother’s door at dawn. An India Book of Records 2027 record holder, launched by Shri Pushkar Singh Dhami, Chief Minister of Uttarakhand.',
                 about=['Indian Armed Forces', 'Nathu La and Cho La clashes', 'Bangladesh Liberation War', 'Kargil War', 'Tiger Hill', 'MARCOS', 'Garud Commando Force', 'Para (Special Forces)', 'National War Memorial (India)'], year=2025, status='Published',
                 more={'isbn': '9367395213', 'datePublished': '2025-02', 'bookFormat': 'https://schema.org/Paperback', 'award': 'India Book of Records 2027', 'sameAs': 'https://www.amazon.in/Guardians-Gale-Unsung-Breath-Heroes/dp/9367395213'}),
    'varunah': dict(tpl='varunah.html', out='sham-no-varunah/index.html', up='../', path='sham-no-varunah/', cover='assets/book-pages/varunah-cover.jpg', name='Sham No Varunah', alt='शं नो वरुणः', sub='A Poetry Collection in Honour of the Indian Navy', genre=['Poetry', 'Military poetry'],
                    desc='शं नो वरुणः: seventy-six poems in honour of the Indian Navy, one for every year of the service under that name. From the monsoon sailors and the Chola fleets to Independence, the war of 1971, the ships India built and the rescues across the Indian Ocean.',
                    about=['Indian Navy', 'INS Khukri', 'Operation Trident', 'INS Vikrant', 'Chhatrapati Shivaji Maharaj', 'Kanhoji Angre', 'Kunjali Marakkar', 'Naval history of India'], year=2026, status='Forthcoming'),
    'sky': dict(tpl='sky.html', out='the-sky-remembers-their-names/index.html', up='../', path='the-sky-remembers-their-names/', cover='assets/book-pages/sky-cover.jpg', name='The Sky Remembers Their Names', sub='A Collection of Poetry Dedicated to the Air Warriors of India', genre=['Poetry', 'Military poetry'],
                desc='Ninety-four poems for the Indian Air Force: for those who fly, those who keep them flying, and those who wait for them to come home. From four Wapiti biplanes at Drigh Road in 1933 to the eve of the centenary.',
                about=['Indian Air Force', 'Nirmal Jit Singh Sekhon', 'Arjan Singh', 'Mehar Singh', 'Subroto Mukerjee', 'Ajay Ahuja', 'Jyoti Prakash Nirala', 'Operation Safed Sagar', 'Siachen', 'History of the Indian Air Force'], year=2026, status='Forthcoming'),
    'armies': dict(tpl='armies.html', out='between-the-two-armies/index.html', up='../', path='between-the-two-armies/', cover='assets/book-pages/armies-cover.jpg', name='Between the Two Armies', sub='How to Choose When Everything Is at Stake', genre=['Nonfiction', 'Philosophy', 'Ethics'],
                   desc='When you stand between two armies, afraid, under pressure, and unsure what is right, how do you choose well, act well, and live with what you have chosen? A nonfiction book in 26 chapters that brings the Gita and the Indian epics into conversation with philosophy, history and psychology.',
                   about=['Decision-making', 'Ethics', 'Bhagavad Gita', 'Mahabharata', 'Arjuna', 'Leadership', 'Courage', 'Stoicism', 'Trolley problem'], year=2026, status='Draft', more={'typicalAgeRange': '12-'}),
}


def faq_html(k):
    out = []
    for q, a in FAQ[k]:
        a = a.replace('शं नो वरुणः', '<span lang="sa">शं नो वरुणः</span>').replace(MAIL, '<a href="mailto:%s">%s</a>' % (MAIL, MAIL))
        out.append('    <div><h3>%s</h3><p>%s</p></div>' % (q, a))
    return '\n'.join(out)


def jsonld(k):
    b = BOOK[k]
    u = U + b['path'] if not b['path'].startswith('http') else b['path']
    book = {"@type": "Book", "@id": u + "#book", "name": b['name'], "alternateName": b.get('alt'), "alternativeHeadline": b['sub'], "author": PERSON, "inLanguage": "en", "genre": b['genre'], "description": b['desc'], "url": u, "image": b.get('image') or U + b['cover'], "about": b['about'], "copyrightYear": b['year'], "copyrightHolder": {"@id": U + "#person"}, "creativeWorkStatus": b['status']}
    book.update(b.get('more', {}))
    g = [{x: y for x, y in book.items() if y}, {"@type": "FAQPage", "@id": u + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[k]]},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Siddhant Kumar", "item": U}, {"@type": "ListItem", "position": 2, "name": "Books", "item": U + "#books"}, {"@type": "ListItem", "position": 3, "name": b.get('short', b['name']), "item": u}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(',', ':'))


def size(f):
    sys.path.insert(0, 'work/venv/lib/python3.13/site-packages')
    from PIL import Image
    return Image.open(R + f).size


def build(k):
    b = BOOK[k]
    s = open(B + b['tpl'], encoding='utf-8').read()
    w, h = size(b['cover'])
    fill = {'jsonld': jsonld(k), 'nav': nav(b['up']), 'foot': foot(b['up']), 'faq': faq_html(k), 'cw': str(w), 'ch': str(h)}
    if k == 'varunah':
        import varunah_data
        fill['poems'] = varunah_data.poems()
    if k == 'sky':
        import sky_data
        fill.update(sky_data.fill())
    if k == 'armies':
        import armies_data
        fill.update(armies_data.fill())
    if k == 'gale':
        import gale_data
        fill.update(gale_data.fill(size))
        j = json.loads(fill['jsonld'])
        j['@graph'][0]['hasPart'] = [{"@type": "CreativeWork", "name": p[0].replace("'", '’'), "genre": "Poem", "position": n, "author": {"@id": U + "#person"}} for n, p in enumerate(gale_data.POEMS, 1)]
        fill['jsonld'] = json.dumps(j, ensure_ascii=False, separators=(',', ':'))
    for a, v in fill.items():
        s = s.replace('{{' + a + '}}', v)
    left = re.findall(r'\{\{\w+\}\}', s)
    assert not left, left
    json.loads(re.search(r'(?s)<script type="application/ld\+json">(.*?)</script>', s).group(1))
    if k == 'gale':
        import gale_sync
        gale_sync.sync()
    os.makedirs(os.path.dirname(R + b['out']), exist_ok=True)
    open(R + b['out'], 'w', encoding='utf-8').write(s)
    print(b['out'], len(s))


if __name__ == '__main__':
    for k in (sys.argv[1:] or list(BOOK)):
        build(k)
