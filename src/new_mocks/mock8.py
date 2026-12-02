# Mock CBA 8: Homework 5 images (class) + a recursive pass over one row of pixels.

_IMG = '''class Image:
    def __init__(self, pixels):
        self.pixels = pixels    # list of rows; each row is a list of (r, g, b) tuples
        self.height = len(pixels)
'''

q1 = dict(
    id="m8-solid-rows", title="Solid Rows", topic="Mock CBA", exam="Mock CBA 8", q=1, diff="Easy",
    recursive=False, fn="solid_rows",
    desc="""<p>As in Homework 5, an image is stored as <code>self.pixels</code>: a list of rows, where each row is a
list of <code>(r, g, b)</code> tuples of integers from 0 to 255. A scanner sometimes produces rows that are a single
flat color, and we want to find them.</p>
<p>Complete the method <code>Image.solid_rows(self)</code>. It returns a list of the <b>indices</b> (integers) of
the rows in which <b>every</b> pixel is exactly the same <code>(r, g, b)</code> tuple, in increasing order. A row
containing a single pixel counts as solid. Every row has at least one pixel. If the image has no rows, or no row is
solid, return an empty list. Do not modify the image.</p>
<p class="hint">Each test shows <code>(your result, whether self.pixels is unchanged)</code> so it can check you didn't change the image.</p>""",
    example='''img = Image([[(0, 0, 0), (0, 0, 0), (0, 0, 0)],
             [(0, 0, 0), (9, 9, 9), (0, 0, 0)],
             [(255, 0, 0), (255, 0, 0), (255, 0, 0)]])
img.solid_rows()                    # Expected: [0, 2]
Image([[(1, 2, 3), (3, 2, 1)]]).solid_rows()   # Expected: []
Image([]).solid_rows()              # Expected: []''',
    starter=_IMG + '''
    def solid_rows(self):
        pass
''',
    solution=_IMG + '''
    def solid_rows(self):
        result = []
        for i in range(len(self.pixels)):
            row = self.pixels[i]
            solid = True
            for pixel in row:
                if pixel != row[0]:
                    solid = False
            if solid:
                result.append(i)
        return result
''',
    setup='''
def sr(pixels):
    original = [list(row) for row in pixels]
    img = Image(pixels)
    out = img.solid_rows()
    return (out, img.pixels == original)
''',
    tests=[("sr([[(0, 0, 0), (0, 0, 0), (0, 0, 0)], [(0, 0, 0), (9, 9, 9), (0, 0, 0)], [(255, 0, 0), (255, 0, 0), (255, 0, 0)]])",
            "([0, 2], True)", False),
           ("sr([[(1, 2, 3), (3, 2, 1)]])", "([], True)", False),
           ("sr([])", "([], True)", False),
           ("sr([[(7, 7, 7)], [(1, 1, 1)]])", "([0, 1], True)", True),
           ("sr([[(5, 5, 5), (5, 5, 5), (5, 5, 6)], [(4, 4, 4), (4, 4, 4)]])", "([1], True)", True),
           ("sr([[(1, 0, 0), (0, 1, 0)], [(2, 2, 2), (2, 2, 2)], [(0, 0, 1), (0, 0, 1)], [(3, 3, 3), (3, 3, 4)]])",
            "([1, 2], True)", True)],
)

q2 = dict(
    id="m8-color-changes", title="Color Changes", topic="Mock CBA", exam="Mock CBA 8", q=2, diff="Medium",
    recursive=True, fn="color_changes",
    desc="""<p>As in Homework 5, a pixel is an <code>(r, g, b)</code> tuple of integers from 0 to 255, and a row
of an image is a list of pixels. An edge detector wants to know how "busy" a row is.</p>
<p>Write a function <code>color_changes(row)</code> that returns the number (an <code>int</code>) of
<b>neighboring</b> pairs of pixels in <code>row</code> that are different, that is, the number of positions
<code>i</code> where <code>row[i] != row[i + 1]</code>. Two pixels are the same only if all three values match.
A row with zero or one pixels has <code>0</code> changes. Do not modify the input row.</p>
<p class="hint">Each test shows <code>(your result, whether the input row is unchanged)</code>.</p>
<p>Your solution must be recursive.</p>""",
    example='''color_changes([(0, 0, 0), (0, 0, 0), (255, 255, 255), (0, 0, 0)])   # Expected: 2
color_changes([(10, 20, 30), (10, 20, 31)])   # Expected: 1
color_changes([])                             # Expected: 0''',
    starter='''def color_changes(row):
    pass
''',
    solution='''def color_changes(row):
    if len(row) < 2:
        return 0
    rest = color_changes(row[1:])
    if row[0] != row[1]:
        return 1 + rest
    return rest
''',
    setup='''
def cc(row):
    original = list(row)
    out = color_changes(row)
    return (out, row == original)
''',
    tests=[("cc([(0, 0, 0), (0, 0, 0), (255, 255, 255), (0, 0, 0)])", "(2, True)", False),
           ("cc([(10, 20, 30), (10, 20, 31)])", "(1, True)", False),
           ("cc([])", "(0, True)", False),
           ("cc([(4, 5, 6)])", "(0, True)", True),
           ("cc([(9, 9, 9), (9, 9, 9), (9, 9, 9)])", "(0, True)", True),
           ("cc([(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0)])", "(3, True)", True),
           ("cc([(0, 0, 0), (1, 1, 1), (0, 0, 0), (0, 0, 0), (1, 1, 1)])", "(3, True)", True)],
)

MOCK = [q1, q2]
