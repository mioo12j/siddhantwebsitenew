"""Between the Two Armies: the question, six choices, the argument between the thinkers and the 26 chapters.
The verdicts are lines from the manuscript. Everything else is retold in plain words from the same chapters."""
import html

ASK = ['When you stand between two armies,', 'afraid,', 'under pressure,', 'and unsure what is right,', 'how do you choose well,', 'act well,', 'and live with what you have chosen?']

# question; left word; right word; what the right side answers if you go left; what the left side answers if you go right; the book; chapter
PICKS = [
    ('A killer asks which way your friend went. Do you tell him the truth?', 'Tell him', 'Lie',
     'Kaushika had vowed never to lie. Robbers asked him where some travellers were hiding, so he told them. The epic says he went to hell for it.',
     'Yudhishthira had never lied either. Then he told Drona one careful half-truth, and his chariot, which had always floated just above the ground, sank to the earth.',
     'A truth that delivers the innocent to their killers has forgotten what truth is for.', 'Chapter 3'),
    ('The brakes have failed. Five people are on the track ahead, one is on the side track. Do you turn?', 'Turn', 'Keep going',
     'Now you’re on a bridge above it, next to a very large stranger. Push him off and the trolley stops. Same sum, one for five. Do you push?',
     'Five people were on that track, and the wheel was in your hands.',
     'Ask three questions, not one: what will happen, what must never be done, and what am I for here?', 'Chapter 3'),
    ('Your own side is wrong, and you know it. Do you stay?', 'Stay', 'Leave',
     'Bhishma stayed, because he had sworn to. He died on a bed of arrows, defending a side he knew was wrong.',
     'Vibhishana left his own brother over what Ravana had done. In some places a traitor is still called a Vibhishana.',
     'Loyalty to your country is a duty. Loyalty to a ruler’s wrongdoing is not.', 'Chapter 18'),
    ('You’re a soldier, and the order is wrong. Do you follow it?', 'Follow it', 'Refuse',
     'At Jallianwala Bagh in 1919 the soldiers followed theirs. Hundreds of unarmed people were killed in a walled garden.',
     'In Peshawar in 1930 Chandra Singh Garhwali’s men were told to fire on unarmed protesters. They refused, and went to prison for it.',
     'Same army, same oath, two opposite choices. One is remembered with shame, the other with pride.', 'Chapter 18'),
    ('Doing the right thing will cost you everything. Do you still do it?', 'Yes', 'No',
     'Roger Boisjoly argued against launching Challenger the night before. They launched. He was right, and his own colleagues shunned him for it.',
     'Hugh Thompson landed his helicopter between his own side’s guns and the villagers of My Lai. He got death threats for it. Was he wrong?',
     'If doing right always paid, it would not need courage at all.', 'Chapter 25'),
    ('You’ve tried a hundred times. Do you go again?', 'Go again', 'Stop',
     'So did Hiroo Onoda. He kept fighting in the jungle for nearly thirty years after his war had ended.',
     'Hanuman had searched every palace in Lanka and found nobody. Then he saw one grove he hadn’t tried. Sita was there.',
     'The question is never only “should I keep going?” It is also “is this still worth going for?”', 'Chapter 25'),
]

VOICES = [
    ('On lying', ('Kant', 'Never lie, not even to the murderer at your door.'), ('Bentham', 'Add it up. The most happiness for the most people.')),
    ('On power', ('Chanakya', 'You want to rule a kingdom? Rule yourself first.'), ('Machiavelli', 'Be loved and feared. If you only get one, take feared.')),
    ('On winning', ('Sun Tzu', 'The best victory is the one you never had to fight for.'), ('Clausewitz', 'In the end it comes down to force. Be ready for that.')),
    ('On hope', ('Nietzsche', 'Hope is the worst of the evils. It only makes the pain last longer.'), ('Stockdale', 'Never lose faith in the end. And look straight at the facts.')),
    ('On fairness', ('Aristotle', 'The best flutes should go to the best flute players.'), ('Rawls', 'Write the rules before you find out who you’ll be.')),
    ('On work', ('Camus', 'The rock always rolls back down. Walk after it, and be happy.'), ('The Gita', 'Do the work with everything you have. Then let go of the result.')),
]

# a chapter, or a chapter and a glimpse of its story
PARTS = [
    ('The Field', 'Where is the real battle fought, how do we know what is right, and why is knowing it not enough to do it?',
     [('The Blind King’s Question', 'He asks what happened. He never asks what he should do.'), 'The Bow on the Chariot Floor', 'The Trolley and the Dice: Knowing What Is Right, and Doing It']),
    ('The Enemy Within', 'What defeats us from the inside, and how do we keep a clear mind under pressure, in an age built to steal our attention and feed our hunger for more?',
     ['Why the Greatest Warriors Fell', 'The Mind Under Pressure', ('The Last Freedom', 'Viktor Frankl had a visa to America. He let it lapse.'), 'The Stolen Mind', 'The Hot Tub: Status and the Hunger for More']),
    ('Power', 'What is power for, and how does a leader earn the right to be followed?',
     [('The Leader Who Drinks Last', 'A desert, a thirsty army, and a king pouring water into the sand.'), 'Chanakya: The Teacher Who Made an Emperor', 'Machiavelli and the Masks of Power', 'Winning Without Fighting: Sun Tzu, Clausewitz and Kautilya', 'Words That Turned Armies and Held Nations Together']),
    ('Lessons from American History', 'What do a nation and its people owe each other, and can a good result ever excuse a terrible deed?',
     [('The Boy Who Carried a Factory in His Head', 'It was the only place customs couldn’t search.'), 'The Man Who Saved Jackson: The Cherokee and the Trail of Tears', 'A House Divided: What a Nation and Its Soldiers Owe Each Other']),
    ('The Soldier’s Choice', 'When must we fight, for whom, and at what cost?',
     [('The Way In, Not the Way Out', 'Abhimanyu was sixteen. He told them he didn’t know how to get back out.'), 'When Your Own Side Is Wrong', 'The Medal and the Bones of a Sage']),
    ('The People Around You', 'Who stands beside us, and whom must we stand beside?',
     [('The Crowd, the Wolf and the Silent Hall', 'One voice spoke up for Draupadi. It came from the wrong side of the hall.'), 'Iron Sharpens Iron: The Friends Who Make Us, and the Friends We Lose']),
    ('Defeat, Time and Becoming', 'How do we keep going when we fall, and what should we build with the one life we have?',
     ['Brave by Doing Brave Things: Discipline, Motivation, Obsession', 'The Builders: Ambition and the Hunger for More', 'Quit Tomorrow', ('The Long Road: Failure, Hope and “Whenever”', 'Amrish Puri was told his face was too harsh for a hero.'), ('Act As You Wish', 'Meera is 24. She has two test results that don’t match, and a bridge that opens in days.')]),
]

# who is on the stage while you read, and a picture of it for people who don't want things to move
STAGE = [
    ('Arjuna has put down his bow. Krishna has a lot to say about it.', 'Paper shadow puppets: Arjuna sits in his chariot with his head in his hand, his bow on the floor. Krishna, who drives it, has turned round to talk to him.'),
    ('Bhishma, on his bed of arrows.', 'A paper shadow puppet: old Bhishma lies on a bed of arrows in front of a red sun going down.'),
    ('Alexander, pouring out the only water his men could find.', 'Paper shadow puppets: Alexander empties a helmet of water into the sand in front of his thirsty soldiers.'),
    ('Samuel Slater, leaving England with a cotton mill in his head.', 'A paper shadow puppet: a boy’s head in profile with gears turning inside it, and a small ship sailing west below him.'),
    ('Abhimanyu, with a chariot wheel, because it was all he had left.', 'Paper shadow puppets: Abhimanyu lifts a chariot wheel over his head, alone inside three rings of soldiers.'),
    ('Draupadi has asked the court a question. Vikarna is the brother who stood up.', 'Paper shadow puppets: old men in a royal court look at the floor. Draupadi stands in the middle with her back to us, and one young man has got to his feet.'),
    ('Sisyphus, going back down for his rock.', 'A paper shadow puppet: Sisyphus walks back down a steep hill after his rock, which is also the sun.'),
]


def e(s):
    return html.escape(s, quote=True)


def picks():
    out = []
    for k, (q, l, r, tol, tor, book, ch) in enumerate(PICKS):
        out.append('''  <article class="pick" data-k="%d" style="--k:%d">
    <h3>%s</h3>
    <div class="field">
      <div class="side l"><button type="button" aria-pressed="false">%s</button><p class="reply">%s</p></div>
      <div class="side r"><button type="button" aria-pressed="false">%s</button><p class="reply">%s</p></div>
    </div>
    <p class="verdict"><span>%s</span> <em>%s</em></p>
  </article>''' % (k, k, e(q), e(l), e(tor), e(r), e(tol), e(book), ch))
    return '\n'.join(out)


def voices():
    p = lambda c, v: '<p class="%s"><b>%s</b> <span>%s</span></p>' % (c, e(v[0]), e(v[1]))
    return '\n'.join('      <li><h3>%s</h3>%s%s</li>' % (e(t), p('l', a), p('r', b)) for t, a, b in VOICES)


def parts():
    out, n = [], 0
    for k, (t, q, ch) in enumerate(PARTS):
        li = '\n'.join('        <li>%s</li>' % (e(c) if isinstance(c, str) else '%s <small>%s</small>' % (e(c[0]), e(c[1]))) for c in ch)
        out.append('''    <section class="seven">
      <img class="act" src="../assets/still/play-%d.webp" alt="%s" width="1000" height="860" loading="lazy">
      <div class="seven-in">
      <h3>%s</h3>
      <p class="q">%s</p>
      <ol start="%d" style="counter-reset:c %d">
%s
      </ol>
      <p class="cap">%s</p>
      </div>
    </section>''' % (k + 1, e(STAGE[k][1]), e(t), e(q), n + 1, n, li, e(STAGE[k][0])))
        n += len(ch)
    assert n == 26, n
    return '\n'.join(out)


def fill():
    return {'ask': ' '.join('<span>%s</span>' % e(a) for a in ASK), 'picks': picks(), 'voices': voices(), 'parts': parts()}


if __name__ == '__main__':
    print({k: len(v) for k, v in fill().items()})
    for p in PICKS:
        print(len(p[3]), len(p[4]), len(p[5]), p[0])
