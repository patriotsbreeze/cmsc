"""Mock CBA 6: HW7 music classes (Q1) + string recursion (Q2)."""

_HW7 = '''class Duration:
    def __init__(self, mins, secs):
        self.mins = mins
        self.secs = secs

    def in_seconds(self):
        return self.mins * 60 + self.secs


class Song:
    def __init__(self, title, artist, length):
        self.title = title
        self.artist = artist
        self.length = length    # a Duration


class Playlist:
    def __init__(self, name, songs):
        self.name = name
        self.songs = songs      # list of Song objects
'''

q1 = dict(
    id="m6-play-until", title="Commute Cutoff", topic="Mock CBA", exam="Mock CBA 6", q=1, diff="Medium",
    recursive=False, fn="play_until",
    desc="""<p>This uses the <code>Duration</code>, <code>Song</code> and <code>Playlist</code> classes from
Homework 7 (trimmed down). Each <code>Song</code> has a <code>length</code>, which is a <code>Duration</code>.</p>
<p>Your commute has a fixed length, and you want to know which songs you will hear in full. Complete the method
<code>Playlist.play_until(self, limit)</code>, where <code>limit</code> is a <code>Duration</code>. Songs are played
in playlist order starting from the first one. The method returns a list of the <b>titles</b> of the songs that
finish playing no later than <code>limit</code>: keep adding songs while the total time so far is
<b>less than or equal to</b> <code>limit</code>, and stop at the first song that would push the total past
<code>limit</code> (no later songs are included, even short ones).</p>
<p>If the playlist is empty, or the first song is already longer than <code>limit</code>, return an empty list.
Do not modify the playlist.</p>
<p class="hint">Each test shows <code>(your result, the playlist's titles afterwards)</code> so it can check you didn't change the playlist.</p>""",
    example='''p = Playlist("commute", [Song("Wake Up", "A", Duration(3, 0)),
                         Song("Drive", "B", Duration(4, 30)),
                         Song("Long Jam", "C", Duration(9, 0)),
                         Song("Short", "D", Duration(0, 45))])
p.play_until(Duration(10, 0))    # Expected: ['Wake Up', 'Drive']
p.play_until(Duration(7, 30))    # Expected: ['Wake Up', 'Drive']
p.play_until(Duration(2, 59))    # Expected: []''',
    starter=_HW7 + '''
    def play_until(self, limit):
        pass
''',
    solution=_HW7 + '''
    def play_until(self, limit):
        total = 0
        titles = []
        for song in self.songs:
            total = total + song.length.in_seconds()
            if total > limit.in_seconds():
                return titles
            titles.append(song.title)
        return titles
''',
    setup='''
def pu(specs, m, s):
    songs = []
    for t, sm, ss in specs:
        songs.append(Song(t, "X", Duration(sm, ss)))
    p = Playlist("p", songs)
    r = p.play_until(Duration(m, s))
    return (r, [x.title for x in p.songs])

COMMUTE = [("Wake Up", 3, 0), ("Drive", 4, 30), ("Long Jam", 9, 0), ("Short", 0, 45)]
''',
    tests=[("pu(COMMUTE, 10, 0)", "(['Wake Up', 'Drive'], ['Wake Up', 'Drive', 'Long Jam', 'Short'])", False),
           ("pu(COMMUTE, 7, 30)", "(['Wake Up', 'Drive'], ['Wake Up', 'Drive', 'Long Jam', 'Short'])", False),
           ("pu(COMMUTE, 2, 59)", "([], ['Wake Up', 'Drive', 'Long Jam', 'Short'])", False),
           ("pu([], 5, 0)", "([], [])", True),
           ("pu(COMMUTE, 16, 29)", "(['Wake Up', 'Drive'], ['Wake Up', 'Drive', 'Long Jam', 'Short'])", True),
           ("pu(COMMUTE, 16, 30)", "(['Wake Up', 'Drive', 'Long Jam'], ['Wake Up', 'Drive', 'Long Jam', 'Short'])", True),
           ("pu([('a', 0, 50), ('b', 0, 20)], 1, 10)", "(['a', 'b'], ['a', 'b'])", True)],
)

q2 = dict(
    id="m6-drum-decode", title="Drum Machine Decoder", topic="Mock CBA", exam="Mock CBA 6", q=2, diff="Medium",
    recursive=True, fn="decode",
    desc="""<p>A drum machine saves beat patterns in a compressed form. A pattern is a string made of
<b>pairs</b> of characters: a drum symbol (for example <code>"x"</code> for a kick, <code>"o"</code> for a snare,
<code>"."</code> for a rest) (which can be any single character, even a digit) followed by a single digit from <code>1</code> to <code>9</code> saying how many times in
a row that symbol is played.</p>
<p>Write a function <code>decode(pattern)</code> that returns the expanded string, with the pairs expanded
in order. The input always has an even length and every second character is a digit from 1 to 9.
An empty pattern returns the empty string <code>""</code>. The same symbol may appear in more than one pair;
just expand each pair on its own.</p>
<p>Your solution must be recursive.</p>""",
    example='''decode("x2.1o3")    # Expected: 'xx.ooo'
decode("x1x1")      # Expected: 'xx'
decode("")          # Expected: '' ''',
    starter='''def decode(pattern):
    pass
''',
    solution='''def decode(pattern):
    if pattern == "":
        return ""
    return pattern[0] * int(pattern[1]) + decode(pattern[2:])
''',
    setup='',
    tests=[('decode("x2.1o3")', "'xx.ooo'", False), ('decode("x1x1")', "'xx'", False), ('decode("")', "''", False),
           ('decode("o9")', "'ooooooooo'", True), ('decode(".4x1.3")', "'....x...'", True),
           ('decode("a1b1c1d1")', "'abcd'", True), ('decode("12")', "'11'", True)],
)

MOCK = [q1, q2]
