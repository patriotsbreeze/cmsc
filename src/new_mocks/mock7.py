"""Mock CBA 7: a ledger class question and a recursion-over-n question."""

_LEDGER = '''class Ledger:
    def __init__(self, owner, opening):
        self.owner = owner
        self.opening = opening      # starting balance (an int)
        self.transactions = []      # list of (description, amount) tuples

    def record(self, description, amount):
        # positive amount = money in, negative amount = money out
        self.transactions.append((description, amount))
'''

q1 = dict(
    id="m7-first-overdraft", title="Overdraft Alert", topic="Mock CBA", exam="Mock CBA 7", q=1, diff="Medium",
    recursive=False, fn="first_overdraft",
    desc="""<p>A small coffee shop keeps its books with a <code>Ledger</code> class. <code>self.opening</code> is the
balance (an integer number of dollars) before any transactions, and <code>self.transactions</code> is a list of
<code>(description, amount)</code> tuples in the order they happened. A positive <code>amount</code> is money coming
in; a negative <code>amount</code> is money going out.</p>
<p>Complete the method <code>first_overdraft(self)</code>. Starting from <code>self.opening</code>, apply the
transactions in order. Return the <b>description</b> of the first transaction after which the running balance is
<b>strictly less than 0</b>. A balance of exactly 0 is not an overdraft. If the balance never drops below 0
(including when there are no transactions), return <code>None</code>.</p>
<p>Do not modify <code>self.opening</code> or <code>self.transactions</code>.</p>
<p class="hint">Each test shows <code>(your result, the ledger's opening balance afterwards, the number of
transactions afterwards)</code> so it can check you didn't change the ledger.</p>""",
    example='''book = Ledger("Bean There", 100)
book.record("beans", -60)
book.record("sales", 30)       # balance 70
book.record("rent", -90)       # balance -20
book.record("milk", -10)       # balance -30
book.first_overdraft()         # Expected: 'rent'
Ledger("Empty", 5).first_overdraft()   # Expected: None''',
    starter=_LEDGER + '''
    def first_overdraft(self):
        pass
''',
    solution=_LEDGER + '''
    def first_overdraft(self):
        balance = self.opening
        for description, amount in self.transactions:
            balance += amount
            if balance < 0:
                return description
        return None
''',
    setup='''
def od(opening, records):
    book = Ledger("shop", opening)
    for description, amount in records:
        book.record(description, amount)
    result = book.first_overdraft()
    return (result, book.opening, len(book.transactions))
''',
    tests=[('od(100, [("beans", -60), ("sales", 30), ("rent", -90), ("milk", -10)])', "('rent', 100, 4)", False),
           ("od(5, [])", "(None, 5, 0)", False),
           ('od(50, [("cups", -50), ("sales", 10)])', "(None, 50, 2)", True),
           ('od(0, [("refund", -1)])', "('refund', 0, 1)", True),
           ('od(-10, [("sales", 5), ("tip", 20)])', "('sales', -10, 2)", True),
           ('od(10, [("a", -20), ("b", 30), ("c", -40)])', "('a', 10, 3)", True)],
)

q2 = dict(
    id="m7-boarding-calls", title="Boarding Calls", topic="Mock CBA", exam="Mock CBA 7", q=2, diff="Medium",
    recursive=True, fn="boarding_calls",
    desc="""<p>An airline boards a plane from the back row to the front. The rows are numbered <code>1</code> to
<code>n</code>, so the gate agent calls row <code>n</code> first and row <code>1</code> last. Rows whose number is a
multiple of <code>skip</code> are exit rows that were already seated, so they are <b>not</b> called.</p>
<p>Write a function <code>boarding_calls(n, skip)</code> that returns a string of the row numbers that get called,
from <code>n</code> down to <code>1</code>, separated by single spaces (no leading or trailing space).
<code>n</code> is a non-negative integer and <code>skip</code> is a positive integer. If no rows are called
(for example when <code>n</code> is 0), return the empty string <code>""</code>.</p>
<p>Your solution must be recursive.</p>""",
    example='''boarding_calls(7, 3)    # Expected: '7 5 4 2 1'
boarding_calls(6, 2)    # Expected: '5 3 1'
boarding_calls(0, 4)    # Expected: \'\'''',
    starter='''def boarding_calls(n, skip):
    pass
''',
    solution='''def boarding_calls(n, skip):
    if n == 0:
        return ""
    rest = boarding_calls(n - 1, skip)
    if n % skip == 0:
        return rest
    if rest == "":
        return str(n)
    return str(n) + " " + rest
''',
    setup='',
    tests=[("boarding_calls(7, 3)", "'7 5 4 2 1'", False),
           ("boarding_calls(6, 2)", "'5 3 1'", False),
           ("boarding_calls(0, 4)", "''", False),
           ("boarding_calls(5, 1)", "''", True),
           ("boarding_calls(1, 2)", "'1'", True),
           ("boarding_calls(12, 5)", "'12 11 9 8 7 6 4 3 2 1'", True),
           ("boarding_calls(3, 3)", "'2 1'", True)],
)

MOCK = [q1, q2]
