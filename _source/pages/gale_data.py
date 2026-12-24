"""Guardians in the Gale: who speaks in each poem, and the words that stand in each place of the journey."""
from html import escape
e = lambda s: escape(s, quote=False).replace("'", '’').replace('A P Singh', 'A\u00a0P\u00a0Singh').replace('K T Parnaik', 'K\u00a0T\u00a0Parnaik')

# n, poem, who is speaking, the lines shown, 1 = the one speaking is not a person, who wrote back about it
POEMS = [
    ('Echoes of Nathu La', 'A jawan on the pass, 1967', ["Beneath the indifferent stars of Nathu La,", "where silence speaks louder than war's roar"], 0),
    ("Liberation's Shadow", 'A soldier in the monsoon, 1971', ["We marched not for conquest, not for pride,", "But for a neighbor's freedom, their voices tied"], 0),
    ('Battle Hymn at Midnight', 'One of the men climbing Tiger Hill', ["The winds may howl, the frost may bite,", "But our fire burns fierce in the dead of night."], 0),
    ('The Silent Ridge', 'A soldier with letters from home', ["The letters I hold are soaked with tears,", "Of a mother's love, of distant years."], 0),
    ('The Silence After Victory', 'A soldier, once the guns stop', ["Peace is a beautiful thing to hold,", "Yet its creation is harsh and cold."], 0),
    ('The Weight of Sacrifice', 'A mother', ["A knock came at dawn, shattering the calm,", "A sound too heavy, a silent alarm."], 0),
    ('Unyielding Flames', 'A sentry on the border, 2002', ["Fear is a shadow we will not meet,", "For he who fears conquered is sure of defeat."], 0),
    ('The Fire Within', 'A commando in Mumbai, 26/11', ["No god nor devil can halt my hand,", "I fight for justice, for my sacred land."], 0),
    ('The Folded Pride', 'The flag', ["I once danced with the wind, proud and high,", "A beacon of hope beneath the open sky.", "But now I fold, in solemn embrace,", "To cradle the hero who kept me in place."], 1,
     ("Your unique approach of writing from the flag's perspective is commendable, particularly in its tribute to our brave soldiers.", 'Asha Singh', 'Joint Director, Rajya Sabha Secretariat, Parliament of India')),
    ("Red Devils' Reflections", 'A Para commando, before he sleeps', ["The height of peace has yet to kiss the sky,", "But its roots run deep where hearts still cry."], 0),
    ('Wings of Vigilance', 'The Garuds', ["For though no songs may call our name,", "The night remembers, and keeps our flame."], 0,
     ("The poems, 'Wings of Vigilance' and 'The Eternal Watch' are very impressive and catch the spirit of our esteemed organisation.", 'Air Chief Marshal A P Singh', 'Chief of the Air Staff, Indian Air Force')),
    ('The Silent Depths', 'The sea', ["I am the sea, eternal and vast,", "Cradle of heroes, shadows cast."], 1),
    ("A Soldier's Farewell Letter", 'A husband and father', ["When you read this, time may decide,", "I'll either return to stand by your side,", "or wrapped in the tricolour, I may lie still,", "my love eternal, my duty fulfilled."], 0),
    ('The Unknown Soldier', 'For the spies nobody can thank', ["No medals gleam upon their chest,", "No hymns rise to recount their quest."], 0),
    ('The Price of Peace', 'A soldier, a mother, a spy', ["Peace isn't just the end of pain;", "It's a vow fulfilled through sacrifice's strain."], 0,
     ('Siddhant, your voice is needed.', 'Surgeon Vice Admiral Arti Sarin', 'Director General, Armed Forces Medical Services')),
    ('Echoes in the Embers', 'A son, holding his father’s medal', ["I was merely a child, not ready to grasp", "The weight of his absence, the future's unclasp."], 0),
    ('The History of Sovereignty', 'The country, from indigo to Kargil', ["No swords were drawn, yet battles were won,", "A land reclaimed beneath the sun."], 0),
    ('The Shadow of a Flag', 'The flag’s shadow', ["I am the shadow beneath the flag,", "Silent and steady where memories drag."], 1),
    ('The River of Valor', 'A river', ["I am the river where silence weeps,", "Through fractured stones and timeless deeps."], 1),
    ('The Unseen Thread', 'A thread in a uniform', ["I was born in silence, on a weaver's loom,", "In a humble corner, no glory, no room."], 1),
    ('The Eternal Watch', 'For everyone still on duty', ["No clock may tick, no bell may chime,", "Yet their vigilance defies all time.", "In the constellations, their spirits gleam,", "Guarding the heart of every dream."], 0),
]
P = {p[0]: p for p in POEMS}

# place, id, heading, year, the one line above the poem, poem, which of its lines, extra attributes, what the picture shows
PLACES = [
    ('stand', 'wind', 'Scroll as fast as you like.|He won’t move.', '', '', '', None, '', 'A paper soldier in a helmet stands in tall paper grass while rain and loose pages blow past him'),
    ('nathu', 'nathu-la', 'Nathu La', '1967', 'A jawan on the pass, fourteen thousand feet up, writing his vows in the frost.', 'Echoes of Nathu La', None, '', 'Night on a snowbound pass: a sentry made of folded paper, his red scarf in the wind, beside a line of barbed wire'),
    ('east', 'the-marshes', 'The marshes', '1971', 'Monsoon. A soldier is marching for somebody else’s freedom.', "Liberation's Shadow", None, '', 'Folded-paper soldiers wade through a river in the rain with their rifles held above their heads'),
    ('climb', 'tiger-hill', 'Tiger Hill', '1999', 'The orders said capture it. So they’re climbing, at night, under fire.', 'Battle Hymn at Midnight', None, ' data-from=".05" data-to="1.45"', 'Paper soldiers in white climb a cliff on ropes at night while tracer fire crosses the sky'),
    ('climb', 'the-shadow', 'Not the flag. Its shadow.', '', 'The flag flies. Its shadow stays with them.', 'The Shadow of a Flag', None, ' data-from="2.35" data-to="3.45"', 'First light on the summit: three soldiers around the Indian flag, and its shadow lying across the snow'),
    ('sea', 'the-sea', 'The sea', '', 'This is the sea talking. She knows where the Navy’s MARCOS are. She won’t say.', 'The Silent Depths', None, '', 'Moonlight on a paper sea: marine commandos rise out of the water without a sound'),
    ('sky', 'the-sky', 'The sky', '', 'The Air Force’s Garuds, on the way down. You’ll never hear about it.', 'Wings of Vigilance', None, '', 'At first light three commandos slide down ropes from a paper helicopter above the mountains'),
    ('drop', 'red-devils', 'Red Devils', '', 'A Para commando is writing this one, before he sleeps.', "Red Devils' Reflections", None, '', 'Maroon paper parachutes come down through a red evening sky'),
    ('letter', 'the-letter', 'The letter', '', 'A husband and father, by a light that won’t stay still.', "A Soldier's Farewell Letter", None, ' data-to="1.35"', 'A paper soldier writes a letter home by the light of a lantern'),
    ('door', 'the-door', 'The door', '', 'Dawn. She knows before they say it.', 'The Weight of Sacrifice', None, '', 'Two officers stand at a lit doorway; the door has opened and a mother is standing there'),
    ('fold', 'the-flag', 'The flag', '', 'Now it’s the flag’s turn to speak.', 'The Folded Pride', None, '', 'An officer in white gloves holds the Indian flag, folded with the wheel on top'),
    ('flame', 'the-flame', 'The flame', '', 'A boy at the National War Memorial. The medal in his hand was his father’s.', 'Echoes in the Embers', None, '', 'A boy with a medal in his hand looks at a flame burning on a stone altar'),
    ('watch', 'still-there', 'The rain stopped.|The clocks stopped.|He didn’t.', '', '', '', None, ' data-from=".25" data-to="1.05"', 'The same paper soldier, still standing, with the rain hanging motionless in the air around him'),
    ('watch', 'the-eternal-watch', '', '', '', 'The Eternal Watch', None, ' data-from="2.15" data-to="9"', 'Stars above the soldier join up into a second soldier keeping watch'),
]


def places():
    out = []
    for at, i, h, y, who, poem, _, extra, alt in PLACES:
        o = ['    <article class="say s-%s" id="%s" data-at="%s"%s>' % (i, i, at, extra)]
        o.append('      <picture class="pic"><source media="(max-aspect-ratio:1/1)" srcset="assets/still/%s-tall.webp" width="780" height="1240"><img src="assets/still/%s.webp" alt="%s" width="1440" height="900" loading="lazy"></picture>' % (i, i, escape(e(alt), quote=True)))
        o.append('      <div class="in">')
        if h:
            o.append('        <h2>%s%s</h2>' % (e(h).replace('|', '<br>'), ' <span class="y">%s</span>' % y if y else ''))
        if who:
            o.append('        <p class="who">%s</p>' % e(who))
        if poem:
            o.append('        <blockquote>%s</blockquote>\n        <p class="poem">%s</p>' % (' '.join('<span>%s</span>' % e(x) for x in P[poem][2]), e(poem)))
        o.append('      </div>\n    </article>')
        out.append('\n'.join(o))
    return '\n'.join(out)


def voices():
    out = []
    for n, p in enumerate(POEMS, 1):
        t, who, q, thing = p[:4]
        back = ''
        if len(p) > 4:
            w = p[4]
            back = '<figure class="back"><blockquote>“%s”</blockquote><figcaption>%s, %s, wrote back about this one.</figcaption></figure>' % (e(w[0]).replace(' ’', ' ‘'), e(w[1]), e(w[2]))
        out.append('    <li%s><details name="voice"><summary><b>%s</b> <i>%s</i></summary><div><p class="v">%s</p>%s</div></details></li>' % (' class="thing"' if thing else '', e(who), e(t), '<br>'.join(e(x) for x in q), back))
    return '\n'.join(out)


# the letters on the line: scan, width, height, who, office, what they wrote
LINE = [
    ('letter-4', 'Air Chief Marshal A P Singh', 'Chief of the Air Staff', '…very impressive and catch the spirit of our esteemed organisation.', ''),
    ('letter-3', 'Lt Gen K T Parnaik (Retd)', 'Governor of Arunachal Pradesh', 'What you have created is a tribute to the brave and their kin.', ''),
    ('letter-1', 'Yogi Adityanath', 'Chief Minister, Uttar Pradesh', 'वह सचमुच हृदय को स्पर्श करती है।', ' lang="hi"'),
    ('letter-6', 'Asha Singh', 'Rajya Sabha Secretariat, Parliament of India', 'Your unique approach of writing from the flag’s perspective is commendable…', ''),
]


def line(size):
    out = []
    for f, n, o, q, l in LINE:
        w, h = size('book 1/assets/%s.jpg' % f)
        out.append('      <li><figure><img src="assets/%s.jpg" alt="The letter from %s" width="%d" height="%d" loading="lazy"><figcaption><q%s>%s</q><b>%s</b><span>%s</span></figcaption></figure></li>' % (f, e(n), w, h, l, e(q), e(n), e(o)))
    return '\n'.join(out)


def fill(size=None):
    return {'places': places(), 'voices': voices(), 'line': line(size)}
