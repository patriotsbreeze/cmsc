_VERSION_HEAD = '''class Version:
    def __init__(self, major, minor):
        self.major = major      # non-negative int
        self.minor = minor      # non-negative int

    def __str__(self):
        return f"v{self.major}.{self.minor}"
'''

q1 = dict(
    id="m10-app-versions", title="App Update Versions", topic="Mock CBA", exam="Mock CBA 10", q=1, diff="Easy",
    recursive=False, fn="__lt__",
    desc="""<p>An app store labels each release of an app with a <code>Version</code> that has a
<code>major</code> and a <code>minor</code> number (both non-negative integers), printed like
<code>v2.10</code>. The store needs to compare versions to decide whether an update is available.</p>
<p>Complete two special methods on <code>Version</code>:</p>
<ul><li><code>__eq__(self, other)</code>: return <code>True</code> when both the <code>major</code> and the
<code>minor</code> numbers match, and <code>False</code> otherwise.</li>
<li><code>__lt__(self, other)</code>: return <code>True</code> when <code>self</code> is an <b>older</b> release
than <code>other</code>. A version with a smaller <code>major</code> number is older. When the
<code>major</code> numbers are equal, the one with the smaller <code>minor</code> number is older.
Equal versions are not older than each other, so <code>__lt__</code> returns <code>False</code> for them.</li></ul>
<p>Both methods return a <code>bool</code> and must not modify either version. Compare the numbers as integers:
<code>v2.9</code> is older than <code>v2.10</code>.</p>
<p class="hint">Once <code>__lt__</code> works, <code>sorted()</code>, <code>min()</code> and <code>max()</code> work on
lists of versions. Some tests use <code>str()</code> on the results, which is already written for you.</p>""",
    example='''Version(2, 10) == Version(2, 10)    # Expected: True
Version(2, 10) == Version(2, 1)     # Expected: False
Version(1, 10) < Version(2, 0)      # Expected: True
Version(2, 9) < Version(2, 10)      # Expected: True
Version(3, 0) < Version(3, 0)       # Expected: False''',
    starter=_VERSION_HEAD + '''
    def __eq__(self, other):
        pass

    def __lt__(self, other):
        pass
''',
    solution=_VERSION_HEAD + '''
    def __eq__(self, other):
        return self.major == other.major and self.minor == other.minor

    def __lt__(self, other):
        if self.major != other.major:
            return self.major < other.major
        return self.minor < other.minor
''',
    setup='''
def order(pairs):
    versions = [Version(a, b) for a, b in pairs]
    return [str(v) for v in sorted(versions)]
''',
    tests=[("Version(2, 10) == Version(2, 10)", "True", False),
           ("Version(2, 10) == Version(2, 1)", "False", False),
           ("Version(1, 10) < Version(2, 0)", "True", False),
           ("Version(2, 9) < Version(2, 10)", "True", True),
           ("Version(3, 0) < Version(3, 0)", "False", True),
           ("Version(2, 0) < Version(1, 10)", "False", True),
           ("order([(2, 10), (2, 9), (10, 0), (1, 99), (2, 0)])", "['v1.99', 'v2.0', 'v2.9', 'v2.10', 'v10.0']", True)],
)

q2 = dict(
    id="m10-mirror-ticket", title="Mirrored Ticket Number", topic="Mock CBA", exam="Mock CBA 10", q=2, diff="Easy",
    recursive=True, fn="mirror_digits",
    desc="""<p>A broken ticket printer prints every ticket number backwards. To test the printer's replacement,
you need to produce exactly what the broken one printed.</p>
<p>Write a function <code>mirror_digits(n)</code> that takes a non-negative integer <code>n</code> and returns a
<b>string</b> containing the digits of <code>n</code> in reverse order. Every digit is kept, so zeros at the end of
<code>n</code> become zeros at the start of the result (for example, <code>1200</code> gives <code>"0021"</code>).
A single-digit number, including <code>0</code>, gives a one-character string of that digit.</p>
<p class="hint">Use <code>n % 10</code> to get the last digit and <code>n // 10</code> to drop it.</p>
<p>Your solution must be recursive.</p>""",
    example='''mirror_digits(1234)    # Expected: '4321'
mirror_digits(1200)    # Expected: '0021'
mirror_digits(7)       # Expected: '7'
''',
    starter='''def mirror_digits(n):
    pass
''',
    solution='''def mirror_digits(n):
    if n < 10:
        return str(n)
    return str(n % 10) + mirror_digits(n // 10)
''',
    setup='',
    tests=[("mirror_digits(1234)", "'4321'", False),
           ("mirror_digits(1200)", "'0021'", False),
           ("mirror_digits(7)", "'7'", False),
           ("mirror_digits(0)", "'0'", True),
           ("mirror_digits(10)", "'01'", True),
           ("mirror_digits(90807)", "'70809'", True),
           ("mirror_digits(11111)", "'11111'", True)],
)

MOCK = [q1, q2]
