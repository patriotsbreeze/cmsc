"""Mock CBA 9: club directory (class with a dict of lists) + capping scores (recursion)."""

_CLUBS = '''class ClubDirectory:
    def __init__(self):
        self.clubs = {}     # club name -> list of member names

    def join(self, club, student):
        if club not in self.clubs:
            self.clubs[club] = []
        if student not in self.clubs[club]:
            self.clubs[club].append(student)
'''

q1 = dict(
    id="m9-leave-all", title="Graduating Member", topic="Mock CBA", exam="Mock CBA 9", q=1, diff="Medium",
    recursive=False, fn="leave_all",
    desc="""<p>The student activities office keeps a <code>ClubDirectory</code>. The attribute
<code>self.clubs</code> is a dictionary that maps a club name to a list of the names of its members.
The <code>join</code> method guarantees a student appears <b>at most once</b> in any one club's list.</p>
<p>When a student graduates, they leave every club. Complete the method <code>leave_all(self, student)</code>, which:</p>
<ul><li>removes <code>student</code> from the member list of every club they belong to, leaving the other members in their original order;</li>
<li>deletes a club from <code>self.clubs</code> entirely if removing the student leaves it with no members;</li>
<li>returns the number of clubs the student was removed from (an <code>int</code>).</li></ul>
<p>If the student is not in any club, nothing changes and the method returns <code>0</code>. Clubs the student
was not in must be left unchanged.</p>
<p class="hint">Each test shows <code>(your result, self.clubs afterwards)</code> so it can check the directory was updated correctly.</p>""",
    example='''d = ClubDirectory()
d.join("chess", "ana")
d.join("chess", "ben")
d.join("debate", "ana")
d.join("film", "cal")

d.leave_all("ana")    # Expected: 2
d.clubs               # Expected: {'chess': ['ben'], 'film': ['cal']}
d.leave_all("zoe")    # Expected: 0
d.leave_all("cal")    # Expected: 1
d.clubs               # Expected: {'chess': ['ben']}''',
    starter=_CLUBS + '''
    def leave_all(self, student):
        pass
''',
    solution=_CLUBS + '''
    def leave_all(self, student):
        count = 0
        empty = []
        for club in self.clubs:
            members = self.clubs[club]
            if student in members:
                members.remove(student)
                count += 1
                if members == []:
                    empty.append(club)
        for club in empty:
            del self.clubs[club]
        return count
''',
    setup='''
def make(pairs):
    d = ClubDirectory()
    for club, student in pairs:
        d.join(club, student)
    return d

def la(pairs, student):
    d = make(pairs)
    r = d.leave_all(student)
    return (r, d.clubs)

SAMPLE = [("chess", "ana"), ("chess", "ben"), ("debate", "ana"), ("film", "cal")]
''',
    tests=[('la(SAMPLE, "ana")', "(2, {'chess': ['ben'], 'film': ['cal']})", False),
           ('la(SAMPLE, "zoe")', "(0, {'chess': ['ana', 'ben'], 'debate': ['ana'], 'film': ['cal']})", False),
           ('la(SAMPLE, "cal")', "(1, {'chess': ['ana', 'ben'], 'debate': ['ana']})", False),
           ('la([], "ana")', "(0, {})", True),
           ('la([("a", "x"), ("b", "x"), ("c", "x")], "x")', "(3, {})", True),
           ('la([("band", "ana"), ("band", "ben"), ("band", "cal"), ("band", "dee")], "ben")',
            "(1, {'band': ['ana', 'cal', 'dee']})", True),
           ('la([("a", "x"), ("b", "y"), ("c", "x"), ("c", "y")], "y")', "(2, {'a': ['x'], 'c': ['x']})", True)],
)

q2 = dict(
    id="m9-cap-scores", title="Capped Scores", topic="Mock CBA", exam="Mock CBA 9", q=2, diff="Easy",
    recursive=True, fn="cap_scores",
    desc="""<p>A video game leaderboard limits how many points a single round can count for. Scores are stored
as a list of integers.</p>
<p>Write a function <code>cap_scores(scores, cap)</code> that returns a <b>new</b> list of the same length, in the
same order, where every score <b>greater than</b> <code>cap</code> is replaced by <code>cap</code>, and every other
score is kept as is. An empty list gives an empty list. Do not modify <code>scores</code>.</p>
<p class="hint">Each test shows <code>(your result, whether the input list is unchanged)</code>.</p>
<p>Your solution must be recursive.</p>""",
    example='''cap_scores([120, 45, 300, 100], 100)   # Expected: [100, 45, 100, 100]
cap_scores([5, 7], 10)                # Expected: [5, 7]
cap_scores([], 50)                    # Expected: []''',
    starter='''def cap_scores(scores, cap):
    pass
''',
    solution='''def cap_scores(scores, cap):
    if scores == []:
        return []
    first = scores[0]
    if first > cap:
        first = cap
    return [first] + cap_scores(scores[1:], cap)
''',
    setup='''
def cs(scores, cap):
    original = list(scores)
    out = cap_scores(scores, cap)
    return (out, scores == original)
''',
    tests=[("cs([120, 45, 300, 100], 100)", "([100, 45, 100, 100], True)", False),
           ("cs([5, 7], 10)", "([5, 7], True)", False),
           ("cs([], 50)", "([], True)", False),
           ("cs([10, 10, 11], 10)", "([10, 10, 10], True)", True),
           ("cs([999], 0)", "([0], True)", True),
           ("cs([3, 50, 2, 50, 1], 2)", "([2, 2, 2, 2, 1], True)", True),
           ("cs([-5, 0, 5], -1)", "([-5, -1, -1], True)", True)],
)

MOCK = [q1, q2]
