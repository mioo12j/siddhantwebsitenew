"""The Sky Remembers Their Names: every poem title, drawn as five constellations; the runway, the names in the sky and the dates."""
import html

PARTS = [
    ('Part One', 'The Sky Remembers', 'People and moments. Sekhon over Srinagar, one long night at Longewala, the road to Dhaka, the Garuds on watch.', 'an eagle', [
        'Where Duty Took Wing', 'Five Stars Were Never High Enough', 'Not Every Scramble Is for War', 'Five Thousand Hours of Sky', 'Sindoor Across the Infinite Blue',
        'When the Old Warrior Came Home', 'When India’s Wings Were Young', 'Where Eagles Had Not Landed', 'Dawn Over Longewala', 'The Sky Road to Dhaka',
        'Above the Peaks of Safed Sagar', 'Above the White Silence', 'Sixteen Thousand Feet of Resolve', 'The Hands Beneath the Wings', 'Eyes That Never Sleep',
        'The Sky Had Room for Daughters', 'A Nation Builds Its Own Wings', 'When the Sky Became a Canvas', 'The Garuds Keep Watch', 'Those Who Wait Beneath the Sky']),
    ('Part Two', 'A Thousand Hands', 'The fitter, the forecaster, the accountant, the doctor. Everyone who gets an aircraft into the air and never leaves the ground.', 'an open hand', [
        'Before the Wings Can Rise', 'The Language of Lightning', 'The Heart Inside the Engine', 'A Signature Before Dawn', 'The Voice Between Earth and Sky',
        'The Battle Seen on Glass', 'Before the Clouds Decide', 'The Roads That Have No Maps', 'What Readiness Costs', 'The Station That Never Sleeps',
        'Those Who Teach the Sky', 'The Invisible Web', 'The Weapon and the Wisdom', 'The Doctor Beneath the Wings', 'A Runway Is Also a Promise',
        'Rank Without a Cockpit', 'The First Day in Blue', 'The Quiet Room Before the Mission', 'One Station, a Thousand Hands', 'The Air Force Is All of Them']),
    ('Part Three', 'A Century of Wings', 'From four fabric biplanes to the hundredth birthday, one date at a time.', 'a biplane', [
        'Four Wings at the Beginning', 'When the Wapitis Rose', 'Monsoon Over Burma', 'When the Sky Became Ours', 'The Dakotas to Srinagar',
        'Where the Mountains Made a Runway', 'The Day Command Came Home', 'The Hour That Answered', 'When India Passed the Sound', 'December, When Three Forces Moved as One',
        'Parachutes Over Tangail', 'The River Became a Road', 'The Afternoon Above Dhaka', 'Where the Glacier Touches Sky', 'Across the Palm-Shadowed Sea',
        'The Night to Malé', 'What the Ridges Remember', 'When the Ocean Entered the Land', 'When the Mountains Called for Help', 'Toward the Hundredth Dawn']),
    ('Part Four', 'Steel, Signal and Sky', 'Tejas, Rafale, Sukhoi, Netra, Dhruv, the C-17. Twenty machines, and what each of them is trusted with.', 'a fighter', [
        'The Shield That Waits', 'The World Inside a C-17', 'Where Runways End', 'The New Bridge', 'When One Wing Gives Another Sky',
        'The Eye Called Netra', 'The Circle Above the Clouds', 'Many Rings Around the Dawn', 'When Every Sensor Speaks', 'A Sharp Wing, a Steady Hand',
        'The Long Arc of the Sukhoi', 'The Light We Built', 'The Mirage Above the Mountains', 'The Sentinel at Twilight', 'The Jaguar Remembers',
        'The Strength That Carries', 'When Power Hovers', 'Dhruv, the Star That Moves', 'Small Rotors, Highest Skies', 'The Sky Without a Cockpit']),
    ('Part Five', 'Beneath the Same Sky', 'A cadet before the first wings. Children who grow up by the runway lights. Someone at a door, listening.', 'a house with someone at the door', [
        'Before the First Wing', 'The Hand That Taught the Wing', 'The Silence Before the Test', 'Midnight Beneath the Wing', 'When the Veteran Hears the Engines',
        'Children of the Runway Lights', 'Those Who Wait Beneath the Same Sky', 'When the Air Warrior Comes Home Hurt', 'Names That Continue to Fly', 'The Wingman',
        'Command Is a Borrowed Flame', 'The Tricolour from Above', 'Touch the Sky with Glory', 'Where India Meets the Sky']),
]

# star positions on a 100 x 100 sheet, in poem order, and the lines that join them (1-based)
EAGLE = ([(50, 21), (57, 27), (46, 30), (54, 34), (36, 36), (65, 36), (21, 19), (79, 19), (3, 9), (97, 9), (8, 28), (92, 28), (17, 43), (83, 43), (32, 55), (68, 55), (50, 65), (37, 87), (50, 94), (63, 87)],
         [(3, 1), (1, 2), (2, 4), (3, 5), (5, 7), (7, 9), (9, 11), (11, 13), (13, 15), (15, 17), (4, 6), (6, 8), (8, 10), (10, 12), (12, 14), (14, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 17)])
HAND = ([(37, 97), (25, 77), (5, 54), (12, 46), (31, 57), (23, 17), (31, 14), (41, 46), (42, 5), (50, 4), (54, 45), (62, 9), (70, 12), (67, 49), (81, 26), (88, 31), (80, 63), (69, 97), (44, 72), (62, 76)],
        [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (5, 19), (19, 20)])
BIPLANE = ([(3, 27), (23, 27), (42, 27), (58, 27), (77, 27), (97, 27), (9, 56), (23, 56), (43, 59), (57, 59), (77, 56), (91, 56), (40, 45), (60, 45), (50, 46), (45, 13), (55, 79), (35, 82), (65, 82), (50, 34)],
           [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (2, 8), (5, 11), (3, 13), (4, 14), (13, 20), (20, 14), (14, 10), (13, 9), (16, 15), (15, 17), (9, 18), (18, 19), (19, 10)])
JET = ([(50, 2), (45, 24), (55, 24), (32, 37), (68, 37), (44, 36), (56, 36), (42, 45), (58, 45), (8, 82), (92, 82), (8, 88), (92, 88), (42, 88), (58, 88), (45, 98), (55, 98), (50, 14), (50, 29), (50, 72)],
       [(1, 2), (2, 4), (4, 6), (6, 8), (8, 10), (10, 12), (12, 14), (14, 16), (16, 17), (17, 15), (15, 13), (13, 11), (11, 9), (9, 7), (7, 5), (5, 3), (3, 1), (18, 19), (19, 20)])
HOUSE = ([(12, 48), (22, 48), (22, 95), (41, 95), (41, 66), (59, 66), (50, 81), (59, 95), (78, 95), (78, 48), (88, 48), (50, 55), (50, 19), (50, 3)],
         [(13, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (8, 9), (9, 10), (10, 11), (11, 13)])
SHAPES = [EAGLE, HAND, BIPLANE, JET, HOUSE]

RUNWAY = ['Before\nthe wings\ncan rise', 'The heart\ninside\nthe engine', 'A signature\nbefore\ndawn', 'The voice\nbetween earth\nand sky', 'Before\nthe clouds\ndecide', 'The doctor\nbeneath\nthe wings', 'The quiet room\nbefore\nthe mission', 'A runway\nis also\na promise']

NAMES = [
    ('NIRMAL JIT|SINGH SEKHON', 'Flying Officer Nirmal Jit Singh Sekhon', 'December 1971. Six Sabres came for Srinagar, and he took off alone in a Gnat to meet them. The Air Force has one Param Vir Chakra. It is his.'),
    ('ARJAN|SINGH', 'Marshal of the Indian Air Force Arjan Singh', 'From Lyallpur to Burma to the war of 1965, and then a fifth star.'),
    ('MEHAR|SINGH', 'Air Commodore Mehar Singh', '1948. He put a Dakota down at Leh, with Major General Thimayya on board.'),
    ('SUBROTO|MUKERJEE', 'Air Marshal Subroto Mukerjee', '1954. The first Indian to command the Air Force he had helped to build.'),
    ('AJAY|AHUJA', 'Squadron Leader Ajay Ahuja', 'Kargil, 1999. A comrade was down, so he turned back to look for him.'),
    ('JYOTI PRAKASH|NIRALA', 'Corporal Jyoti Prakash Nirala', 'Of the Garud commandos. Ashoka Chakra.'),
    ('AVANI|BHAWANA|MOHANA', 'Avani Chaturvedi, Bhawana Kanth and Mohana Singh', 'The first three women to fly fighters for the Indian Air Force.'),
]

DATES = [
    ('1940s', 'BURMA', 'Monsoon Over Burma', 'The Indian Air Force flies the Second World War through jungle, rain and cloud.'),
    ('15 AUG 1947', 'NEW DELHI', 'When the Sky Became Ours', 'A flypast, on the country’s first day.'),
    ('27 OCT 1947', 'SRINAGAR', 'The Dakotas to Srinagar', 'Dakotas carry Indian troops into the valley, just in time.'),
    ('1948', 'LEH', 'Where the Mountains Made a Runway', 'Mehar Singh lands. The poem asks where courage stops and recklessness begins.'),
    ('1954', 'NEW DELHI', 'The Day Command Came Home', 'Subroto Mukerjee takes over the Air Force he helped to build.'),
    ('SEP 1965', 'ONE HOUR', 'The Hour That Answered', 'That is how soon Arjan Singh said the Air Force would be ready.'),
    ('DEC 1971', 'TANGAIL', 'Parachutes Over Tangail', 'Paratroopers come down in the dusk to cut the road to Dhaka.'),
    ('DEC 1971', 'MEGHNA', 'The River Became a Road', 'The river is in the way, so helicopters carry the soldiers over it.'),
    ('14 DEC 1971', 'DHAKA', 'The Afternoon Above Dhaka', 'One strike on Government House, and the end of the war comes closer.'),
    ('1984', 'SIACHEN', 'Where the Glacier Touches Sky', 'Helicopters start carrying fuel, food and letters to the highest posts in the world.'),
    ('1988', 'MALÉ', 'The Night to Malé', 'Transports fly through the night to stop a coup in the Maldives.'),
    ('1999', 'KARGIL', 'What the Ridges Remember', 'For Ajay Ahuja, and for the crew of the Mi-17.'),
    ('DEC 2004', 'THE COAST', 'When the Ocean Entered the Land', 'After the tsunami the same aircraft bring water, medicine and rescue teams.'),
    ('2013', 'UTTARAKHAND', 'When the Mountains Called for Help', 'The flood rescues, and the twenty lives lost when one of the helicopters went down.'),
    ('2032', '100 YEARS', 'Toward the Hundredth Dawn', 'The Air Force turns a hundred. This poem gets there early.'),
]


def e(s):
    return html.escape(s, quote=True)


def cons():
    out, n = [], 0
    for k, ((part, title, words, shape, poems), (pts, edges)) in enumerate(zip(PARTS, SHAPES)):
        assert len(pts) == len(poems), (title, len(pts), len(poems))
        ln = ''.join('<path pathLength="1" style="--i:%d" d="M%g %gL%g %g"/>' % (i, *pts[a - 1], *pts[b - 1]) for i, (a, b) in enumerate(edges))
        st = ''.join('<g class="st" data-n="%d" style="--i:%d" transform="translate(%g %g)"><circle class="hit" r="4.6"/><circle class="gl" r="%s" fill="url(#g%d)"/><circle class="co" r="%.2f"/></g>' % (n + i + 1, i, x, y, '%.1f' % (3.4 + (i * 7 % 5) * .5) if (k, i) != (4, 13) else '9', k, .58 + (i * 7 % 5) * .09 if (k, i) != (4, 13) else 1.3) for i, (x, y) in enumerate(pts))
        li = '\n'.join('      <li data-n="%d">%s</li>' % (n + i + 1, e(p)) for i, p in enumerate(poems))
        out.append('''  <section class="con%s">
    <figure><svg viewBox="-3 -3 106 106" role="img" aria-label="%s stars that join up into %s"><defs><radialGradient id="g%d"><stop offset="0" stop-color="#cfe2ff" stop-opacity=".95"/><stop offset=".22" stop-color="#8fbcff" stop-opacity=".42"/><stop offset=".55" stop-color="#6ea2f0" stop-opacity=".12"/><stop offset="1" stop-color="#6ea2f0" stop-opacity="0"/></radialGradient></defs><g class="ln">%s</g>%s</svg><figcaption aria-hidden="true"></figcaption></figure>
    <div class="con-in">
    <header><p>%s</p><h3>%s</h3><p class="what">%s</p></header>
    <ol start="%d">
%s
    </ol>
    </div>
  </section>''' % (' flip' if k % 2 else '', 'Twenty' if len(poems) == 20 else 'Fourteen', shape, k, ln, st, part, e(title), e(words), n + 1, li))
        n += len(poems)
    assert n == 94, n
    return '\n'.join(out)


def fill():
    tar = '\n'.join('        <li>%s</li>' % e(t).replace('\n', ' <br>') for t in RUNWAY)
    small = {'NIRMAL JIT|SINGH SEKHON': 'NIRMAL|JIT SINGH|SEKHON', 'JYOTI PRAKASH|NIRALA': 'JYOTI|PRAKASH|NIRALA'}
    nm = '\n'.join('      <li data-w="%s"%s><h3>%s</h3><p>%s</p></li>' % (e(a), ' data-t="%s"' % small[a] if a in small else '', e(b), e(c)) for a, b, c in NAMES)
    dt = '\n'.join('      <li data-a="%s" data-b="%s"><h3>%s</h3><p>%s</p></li>' % (e(a), e(b), e(c), e(t)) for a, b, c, t in DATES)
    return {'stars': cons(), 'tar': tar, 'names': nm, 'dates': dt}


if __name__ == '__main__':
    f = fill()
    print({k: len(v) for k, v in f.items()})
