"""
Problem bank for the CBA3 judge page. build.py verifies every reference
solution with CPython, then embeds this data into index.html.

Each test is (call_expr, expected_expr, hidden). Both are evaluated in the
solution's namespace and compared with ==.
"""

CART_ITEM = '''class Item:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

'''

CART_HEAD = CART_ITEM + '''class Cart:
    def __init__(self, owner):
        self.owner = owner
        self.items = []    # list of Item objects

    def add(self, item):
        self.items.append(item)
'''

CART_SETUP = '''
def make_cart():
    c = Cart("ann")
    c.add(Item("apple", 2, 3))
    c.add(Item("pear", 5, 1))
    c.add(Item("apple", 2, 2))
    return c
'''

CART_EXAMPLE = '''c = Cart("ann")
c.add(Item("apple", 2, 3))
c.add(Item("pear", 5, 1))
c.add(Item("apple", 2, 2))'''

PROBLEMS = [
    # ------------------------------------------------------------ classes
    dict(
        id="cart-total", title="Cart Total", topic="Classes", diff="Easy",
        recursive=False, fn="total",
        desc="""<p>Complete the method <code>Cart.total(self)</code>. It returns the total cost of the cart:
the sum of <code>price * qty</code> over every <code>Item</code> in <code>self.items</code>.</p>
<p>An empty cart costs <code>0</code>.</p>""",
        example=CART_EXAMPLE + "\nc.total()   # 2*3 + 5*1 + 2*2  ->  15",
        starter=CART_HEAD + '''
    def total(self):
        pass
''',
        solution=CART_HEAD + '''
    def total(self):
        t = 0
        for item in self.items:
            t += item.price * item.qty
        return t
''',
        setup=CART_SETUP,
        tests=[
            ("make_cart().total()", "15", False),
            ('Cart("bo").total()', "0", False),
            ('(lambda c: (c.add(Item("tea", 4, 10)), c.total())[1])(Cart("x"))', "40", True),
            ('(lambda c: (c.add(Item("gum", 1, 0)), c.total())[1])(make_cart())', "15", True),
        ],
    ),
    dict(
        id="cart-qty-by-name", title="Quantity By Name", topic="Classes", diff="Easy",
        recursive=False, fn="qty_by_name",
        desc="""<p>Complete <code>Cart.qty_by_name(self)</code>. Return a dictionary that maps each item
name to the total quantity of that name across the cart. The same name can appear in more than one
<code>Item</code>.</p>""",
        example=CART_EXAMPLE + "\nc.qty_by_name()   # {'apple': 5, 'pear': 1}",
        starter=CART_HEAD + '''
    def qty_by_name(self):
        pass
''',
        solution=CART_HEAD + '''
    def qty_by_name(self):
        d = {}
        for item in self.items:
            d[item.name] = d.get(item.name, 0) + item.qty
        return d
''',
        setup=CART_SETUP,
        tests=[
            ("make_cart().qty_by_name()", "{'apple': 5, 'pear': 1}", False),
            ('Cart("bo").qty_by_name()', "{}", False),
            ('(lambda c: (c.add(Item("pear", 9, 4)), c.qty_by_name())[1])(make_cart())',
             "{'apple': 5, 'pear': 5}", True),
        ],
    ),
    dict(
        id="cart-update-qty", title="Update First Match", topic="Classes", diff="Medium",
        recursive=False, fn="update_qty",
        desc="""<p>Complete <code>Cart.update_qty(self, name, new_qty)</code>. Find the <b>first</b> item in
<code>self.items</code> whose name is <code>name</code> and set its <code>qty</code> to
<code>new_qty</code>. Later items with the same name must not change.</p>
<p>Return <code>True</code> if an item was updated and <code>False</code> if no item has that name.</p>
<p class="hint">This is the pattern from the Ed post about <code>break</code> in the classes
be-a-computer exercise: stop after the first match.</p>""",
        example=CART_EXAMPLE + '''
c.update_qty("apple", 9)   # True
c.items[0].qty             # 9
c.items[2].qty             # 2  (second apple unchanged)
c.update_qty("kiwi", 1)    # False''',
        starter=CART_HEAD + '''
    def update_qty(self, name, new_qty):
        pass
''',
        solution=CART_HEAD + '''
    def update_qty(self, name, new_qty):
        for item in self.items:
            if item.name == name:
                item.qty = new_qty
                return True
        return False
''',
        setup=CART_SETUP + '''
def check_update(name, q):
    c = make_cart()
    r = c.update_qty(name, q)
    return (r, [it.qty for it in c.items])
''',
        tests=[
            ('check_update("apple", 9)', "(True, [9, 1, 2])", False),
            ('check_update("kiwi", 1)', "(False, [3, 1, 2])", False),
            ('check_update("pear", 0)', "(True, [3, 0, 2])", True),
            ('Cart("bo").update_qty("apple", 1)', "False", True),
        ],
    ),
    dict(
        id="cart-cheap", title="Cheap Cart", topic="Classes", diff="Medium",
        recursive=False, fn="cheap_cart",
        desc="""<p>Complete <code>Cart.cheap_cart(self, limit)</code>. Return a <b>new</b> <code>Cart</code>
with the same owner that holds only the items whose <code>price</code> is at most
<code>limit</code>, in their original order. The original cart must not change.</p>""",
        example=CART_EXAMPLE + '''
cheap = c.cheap_cart(3)
cheap.owner                         # 'ann'
[i.name for i in cheap.items]       # ['apple', 'apple']
len(c.items)                        # 3  (unchanged)''',
        starter=CART_HEAD + '''
    def cheap_cart(self, limit):
        pass
''',
        solution=CART_HEAD + '''
    def cheap_cart(self, limit):
        new = Cart(self.owner)
        for item in self.items:
            if item.price <= limit:
                new.add(item)
        return new
''',
        setup=CART_SETUP + '''
def check_cheap(limit):
    c = make_cart()
    n = c.cheap_cart(limit)
    return (type(n).__name__, n.owner, [i.name for i in n.items], len(c.items), n is c)
''',
        tests=[
            ("check_cheap(3)", "('Cart', 'ann', ['apple', 'apple'], 3, False)", False),
            ("check_cheap(1)", "('Cart', 'ann', [], 3, False)", False),
            ("check_cheap(5)", "('Cart', 'ann', ['apple', 'pear', 'apple'], 3, False)", True),
        ],
    ),
    dict(
        id="point-dunders", title="Point Operators", topic="Classes", diff="Easy",
        recursive=False, fn="__add__",
        desc="""<p>Complete three special methods on <code>Point</code>:</p>
<ul><li><code>__eq__(self, other)</code>: points are equal when both <code>x</code> and <code>y</code> match.</li>
<li><code>__str__(self)</code>: return the string <code>"(x, y)"</code>.</li>
<li><code>__add__(self, other)</code>: return a <b>new</b> <code>Point</code> whose coordinates are the sums.</li></ul>
<p class="hint"><code>__str__</code> must <b>return</b> the string, not print it.</p>""",
        example='''Point(1, 2) == Point(1, 2)        # True
str(Point(3, -4))                 # '(3, -4)'
Point(1, 2) + Point(3, 4)         # a Point with x=4, y=6''',
        starter='''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        pass

    def __str__(self):
        pass

    def __add__(self, other):
        pass
''',
        solution='''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
''',
        setup='',
        tests=[
            ("Point(1, 2) == Point(1, 2)", "True", False),
            ("Point(1, 2) == Point(2, 1)", "False", False),
            ("str(Point(3, -4))", "'(3, -4)'", False),
            ("(lambda p: (p.x, p.y))(Point(1, 2) + Point(3, 4))", "(4, 6)", False),
            ("(lambda a: (a + Point(1, 1)) is a)(Point(0, 0))", "False", True),
            ("str(Point(0, 0) + Point(-2, 5))", "'(-2, 5)'", True),
        ],
    ),
    dict(
        id="duration-add", title="Duration Add & Compare", topic="Classes", diff="Medium",
        recursive=False, fn="__add__",
        desc="""<p>A <code>Duration</code> stores minutes and seconds, with <code>0 &lt;= secs &lt; 60</code>.
Complete:</p>
<ul><li><code>__add__(self, other)</code>: return a new <code>Duration</code> for the combined time,
carrying extra seconds into minutes.</li>
<li><code>__lt__(self, other)</code>: <code>True</code> when <code>self</code> is shorter than <code>other</code>.
Once this works, <code>sorted()</code> and <code>min()</code> work on durations.</li></ul>
<p class="hint">Same idea as HW7. <code>in_seconds()</code> is already written for you.</p>""",
        example='''d = Duration(3, 45) + Duration(1, 30)
(d.mins, d.secs)                    # (5, 15)
Duration(2, 0) < Duration(1, 59)    # False''',
        starter='''class Duration:
    def __init__(self, mins, secs):
        self.mins = mins
        self.secs = secs

    def in_seconds(self):
        return self.mins * 60 + self.secs

    def __add__(self, other):
        pass

    def __lt__(self, other):
        pass
''',
        solution='''class Duration:
    def __init__(self, mins, secs):
        self.mins = mins
        self.secs = secs

    def in_seconds(self):
        return self.mins * 60 + self.secs

    def __add__(self, other):
        total = self.in_seconds() + other.in_seconds()
        return Duration(total // 60, total % 60)

    def __lt__(self, other):
        return self.in_seconds() < other.in_seconds()
''',
        setup='''
def ms(d):
    return (d.mins, d.secs)
''',
        tests=[
            ("ms(Duration(3, 45) + Duration(1, 30))", "(5, 15)", False),
            ("ms(Duration(0, 59) + Duration(0, 1))", "(1, 0)", False),
            ("Duration(2, 0) < Duration(1, 59)", "False", False),
            ("Duration(1, 59) < Duration(2, 0)", "True", True),
            ("Duration(1, 0) < Duration(1, 0)", "False", True),
            ("[ms(d) for d in sorted([Duration(3, 1), Duration(0, 9), Duration(2, 30)])]",
             "[(0, 9), (2, 30), (3, 1)]", True),
            ("ms(Duration(10, 0) + Duration(0, 0))", "(10, 0)", True),
        ],
    ),
    dict(
        id="bank-withdraw", title="Bank Withdraw", topic="Classes", diff="Medium",
        recursive=False, fn="withdraw",
        desc="""<p>Complete <code>Account.withdraw(self, amount)</code>.</p>
<ul><li>If <code>amount</code> is positive and no more than the balance: subtract it, append
<code>("withdraw", amount)</code> to <code>self.history</code>, and return <code>True</code>.</li>
<li>Otherwise change nothing and return <code>False</code>.</li></ul>""",
        example='''a = Account("kim", 100)
a.withdraw(30)     # True,  balance 70
a.withdraw(500)    # False, balance still 70
a.history          # [('deposit', 100), ('withdraw', 30)]''',
        starter='''class Account:
    def __init__(self, owner, opening):
        self.owner = owner
        self.balance = 0
        self.history = []
        self.deposit(opening)

    def deposit(self, amount):
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        pass
''',
        solution='''class Account:
    def __init__(self, owner, opening):
        self.owner = owner
        self.balance = 0
        self.history = []
        self.deposit(opening)

    def deposit(self, amount):
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.history.append(("withdraw", amount))
        return True
''',
        setup='''
def run(opening, amounts):
    a = Account("kim", opening)
    results = []
    for amt in amounts:
        results.append(a.withdraw(amt))
    return (results, a.balance, a.history)
''',
        tests=[
            ("run(100, [30])", "([True], 70, [('deposit', 100), ('withdraw', 30)])", False),
            ("run(100, [30, 500])", "([True, False], 70, [('deposit', 100), ('withdraw', 30)])", False),
            ("run(50, [50])", "([True], 0, [('deposit', 50), ('withdraw', 50)])", True),
            ("run(50, [0, -5])", "([False, False], 50, [('deposit', 50)])", True),
        ],
    ),
    dict(
        id="gradebook-top", title="Top Student", topic="Classes", diff="Medium",
        recursive=False, fn="top_student",
        desc="""<p><code>Gradebook.grades</code> is a dictionary mapping a student name to a list of scores.
Complete <code>top_student(self)</code>: return the name with the highest average score.</p>
<ul><li>Skip students with an empty score list.</li>
<li>If averages tie, return the name that comes first alphabetically.</li>
<li>If no student has any scores, return <code>None</code>.</li></ul>""",
        example='''g = Gradebook()
g.add("ana", 90); g.add("ana", 70)    # avg 80
g.add("ben", 85)                      # avg 85
g.top_student()                       # 'ben' ''',
        starter='''class Gradebook:
    def __init__(self):
        self.grades = {}

    def add(self, name, score):
        if name not in self.grades:
            self.grades[name] = []
        self.grades[name].append(score)

    def top_student(self):
        pass
''',
        solution='''class Gradebook:
    def __init__(self):
        self.grades = {}

    def add(self, name, score):
        if name not in self.grades:
            self.grades[name] = []
        self.grades[name].append(score)

    def top_student(self):
        best = None
        best_avg = None
        for name in sorted(self.grades):
            scores = self.grades[name]
            if scores == []:
                continue
            avg = sum(scores) / len(scores)
            if best_avg is None or avg > best_avg:
                best = name
                best_avg = avg
        return best
''',
        setup='''
def gb(pairs, empty=()):
    g = Gradebook()
    for name, score in pairs:
        g.add(name, score)
    for name in empty:
        g.grades[name] = []
    return g.top_student()
''',
        tests=[
            ('gb([("ana", 90), ("ana", 70), ("ben", 85)])', "'ben'", False),
            ("gb([])", "None", False),
            ('gb([("zed", 80), ("amy", 80)])', "'amy'", False),
            ('gb([("al", 10)], empty=["bo"])', "'al'", True),
            ('gb([], empty=["bo"])', "None", True),
            ('gb([("cy", 100), ("cy", 0), ("di", 49)])', "'cy'", True),
        ],
    ),
    dict(
        id="portfolio-close", title="Fix A Closing Price", topic="Classes", diff="Medium",
        recursive=False, fn="update_close",
        desc="""<p>A <code>Portfolio</code> keeps a list of <code>Record</code> objects (ticker, date, close).
Complete <code>update_close(self, ticker, date, price)</code>: set <code>close</code> on the
<b>first</b> record whose ticker <b>and</b> date both match, then return <code>True</code>.
Return <code>False</code> if nothing matches. Only one record may change.</p>""",
        example='''p = Portfolio()
p.add(Record("GOOG", "11-03", 170.0))
p.add(Record("AAPL", "11-03", 220.0))
p.update_close("AAPL", "11-03", 225.5)   # True
p.update_close("MSFT", "11-03", 1.0)     # False''',
        starter='''class Record:
    def __init__(self, ticker, date, close):
        self.ticker = ticker
        self.date = date
        self.close = close


class Portfolio:
    def __init__(self):
        self.records = []

    def add(self, record):
        self.records.append(record)

    def update_close(self, ticker, date, price):
        pass
''',
        solution='''class Record:
    def __init__(self, ticker, date, close):
        self.ticker = ticker
        self.date = date
        self.close = close


class Portfolio:
    def __init__(self):
        self.records = []

    def add(self, record):
        self.records.append(record)

    def update_close(self, ticker, date, price):
        for r in self.records:
            if r.ticker == ticker and r.date == date:
                r.close = price
                return True
        return False
''',
        setup='''
def pf(ticker, date, price):
    p = Portfolio()
    p.add(Record("GOOG", "11-03", 170.0))
    p.add(Record("AAPL", "11-03", 220.0))
    p.add(Record("GOOG", "11-04", 172.0))
    p.add(Record("GOOG", "11-03", 999.0))
    r = p.update_close(ticker, date, price)
    return (r, [x.close for x in p.records])
''',
        tests=[
            ('pf("AAPL", "11-03", 225.5)', "(True, [170.0, 225.5, 172.0, 999.0])", False),
            ('pf("MSFT", "11-03", 1.0)', "(False, [170.0, 220.0, 172.0, 999.0])", False),
            ('pf("GOOG", "11-03", 1.0)', "(True, [1.0, 220.0, 172.0, 999.0])", True),
            ('pf("GOOG", "11-04", 2.0)', "(True, [170.0, 220.0, 2.0, 999.0])", True),
            ('pf("AAPL", "11-04", 3.0)', "(False, [170.0, 220.0, 172.0, 999.0])", True),
        ],
    ),
    dict(
        id="library-checkout", title="Library Checkout", topic="Classes", diff="Hard",
        recursive=False, fn="checkout",
        desc="""<p>Complete <code>Library.checkout(self, member, title)</code>. A checkout succeeds only when:</p>
<ul><li><code>title</code> is a key in <code>self.books</code>,</li>
<li>that <code>Book</code> has <code>copies &gt; 0</code>, and</li>
<li>the member does not already have that title.</li></ul>
<p>On success, subtract one copy, append the title to the member's list in
<code>self.loans</code> (create the list if the member is new), and return <code>True</code>.
Otherwise change nothing and return <code>False</code>.</p>""",
        example='''lib = Library([Book("Dune", 1), Book("Emma", 2)])
lib.checkout("raj", "Dune")    # True
lib.checkout("sam", "Dune")    # False (no copies of Dune left)
lib.checkout("raj", "Emma")    # True
lib.checkout("raj", "Emma")    # False (raj already has Emma, though 1 copy is left)
lib.loans                      # {'raj': ['Dune', 'Emma']}''',
        starter='''class Book:
    def __init__(self, title, copies):
        self.title = title
        self.copies = copies


class Library:
    def __init__(self, books):
        self.books = {}     # title -> Book
        for b in books:
            self.books[b.title] = b
        self.loans = {}     # member name -> list of titles

    def checkout(self, member, title):
        pass
''',
        solution='''class Book:
    def __init__(self, title, copies):
        self.title = title
        self.copies = copies


class Library:
    def __init__(self, books):
        self.books = {}     # title -> Book
        for b in books:
            self.books[b.title] = b
        self.loans = {}     # member name -> list of titles

    def checkout(self, member, title):
        if title not in self.books:
            return False
        book = self.books[title]
        if book.copies <= 0:
            return False
        if title in self.loans.get(member, []):
            return False
        book.copies -= 1
        if member not in self.loans:
            self.loans[member] = []
        self.loans[member].append(title)
        return True
''',
        setup='''
def lib_run(steps):
    lib = Library([Book("Dune", 1), Book("Emma", 2)])
    out = []
    for m, t in steps:
        out.append(lib.checkout(m, t))
    return (out, lib.loans, {t: b.copies for t, b in lib.books.items()})
''',
        tests=[
            ('lib_run([("raj", "Dune")])', "([True], {'raj': ['Dune']}, {'Dune': 0, 'Emma': 2})", False),
            ('lib_run([("raj", "Dune"), ("sam", "Dune")])',
             "([True, False], {'raj': ['Dune']}, {'Dune': 0, 'Emma': 2})", False),
            ('lib_run([("raj", "Emma"), ("raj", "Emma")])',
             "([True, False], {'raj': ['Emma']}, {'Dune': 1, 'Emma': 1})", True),
            ('lib_run([("raj", "Ulysses")])', "([False], {}, {'Dune': 1, 'Emma': 2})", True),
            ('lib_run([("raj", "Emma"), ("sam", "Emma"), ("tia", "Emma"), ("raj", "Dune")])',
             "([True, True, False, True], {'raj': ['Emma', 'Dune'], 'sam': ['Emma']}, {'Dune': 0, 'Emma': 0})",
             True),
        ],
    ),

    # ---------------------------------------------------------- recursion
    dict(
        id="sum-squares", title="Sum of Squares", topic="Recursion", diff="Easy",
        recursive=True, fn="sum_squares",
        desc="""<p>Return <code>1² + 2² + ... + n²</code>. Return <code>0</code> when <code>n &lt;= 0</code>.</p>""",
        example='''sum_squares(3)    # 14
sum_squares(0)    # 0''',
        starter='''def sum_squares(n):
    pass
''',
        solution='''def sum_squares(n):
    if n <= 0:
        return 0
    return n * n + sum_squares(n - 1)
''',
        setup='',
        tests=[("sum_squares(3)", "14", False), ("sum_squares(0)", "0", False),
               ("sum_squares(1)", "1", True), ("sum_squares(10)", "385", True),
               ("sum_squares(-4)", "0", True)],
    ),
    dict(
        id="sum-cubes", title="Sum of Cubes", topic="Recursion", diff="Easy",
        recursive=True, fn="sum_cubes",
        desc="""<p>Return <code>1³ + 2³ + ... + n³</code> for <code>n &gt;= 0</code>. From the course practice repo.</p>""",
        example='''sum_cubes(3)    # 36
sum_cubes(0)    # 0''',
        starter='''def sum_cubes(n):
    pass
''',
        solution='''def sum_cubes(n):
    if n == 0:
        return 0
    return n ** 3 + sum_cubes(n - 1)
''',
        setup='',
        tests=[("sum_cubes(3)", "36", False), ("sum_cubes(0)", "0", False),
               ("sum_cubes(1)", "1", True), ("sum_cubes(6)", "441", True)],
    ),
    dict(
        id="factorial", title="Factorial", topic="Recursion", diff="Easy",
        recursive=True, fn="factorial",
        desc="""<p>Return <code>n!</code> for <code>n &gt;= 0</code>. Remember <code>0! = 1</code>.</p>""",
        example='''factorial(5)    # 120
factorial(0)    # 1''',
        starter='''def factorial(n):
    pass
''',
        solution='''def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
''',
        setup='',
        tests=[("factorial(5)", "120", False), ("factorial(0)", "1", False),
               ("factorial(1)", "1", True), ("factorial(10)", "3628800", True)],
    ),
    dict(
        id="power", title="Power", topic="Recursion", diff="Easy",
        recursive=True, fn="power",
        desc="""<p>Return <code>base</code> raised to <code>exp</code>, where <code>exp &gt;= 0</code>.
Don't use <code>**</code> or <code>pow</code>. Anything to the power 0 is <code>1</code>, including <code>power(0, 0)</code>.</p>""",
        example='''power(2, 10)    # 1024
power(7, 0)     # 1
power(0, 0)     # 1''',
        starter='''def power(base, exp):
    pass
''',
        solution='''def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
''',
        setup='',
        tests=[("power(2, 10)", "1024", False), ("power(7, 0)", "1", False),
               ("power(3, 4)", "81", True), ("power(-2, 3)", "-8", True), ("power(0, 0)", "1", True)],
    ),
    dict(
        id="count", title="Count Occurrences", topic="Recursion", diff="Easy",
        recursive=True, fn="count",
        desc="""<p>Return how many times <code>x</code> appears in <code>lst</code>.</p>""",
        example='''count([1, 2, 1, 1], 1)    # 3
count([], 5)              # 0''',
        starter='''def count(lst, x):
    pass
''',
        solution='''def count(lst, x):
    if lst == []:
        return 0
    if lst[0] == x:
        return 1 + count(lst[1:], x)
    return count(lst[1:], x)
''',
        setup='',
        tests=[("count([1, 2, 1, 1], 1)", "3", False), ("count([], 5)", "0", False),
               ('count(["a", "b"], "c")', "0", True), ("count([7, 7, 7], 7)", "3", True)],
    ),
    dict(
        id="reverse-string", title="Reverse a String", topic="Recursion", diff="Easy",
        recursive=True, fn="reverse",
        desc="""<p>Return <code>s</code> reversed. Don't use slicing with a step (<code>[::-1]</code>).</p>""",
        example='''reverse("abc")    # 'cba'
reverse("")       # '' ''',
        starter='''def reverse(s):
    pass
''',
        solution='''def reverse(s):
    if s == "":
        return ""
    return reverse(s[1:]) + s[0]
''',
        setup='',
        tests=[('reverse("abc")', "'cba'", False), ('reverse("")', "''", False),
               ('reverse("a")', "'a'", True), ('reverse("racecar!")', "'!racecar'", True)],
    ),
    dict(
        id="double-all", title="Double Every Element", topic="Recursion", diff="Easy",
        recursive=True, fn="double_all",
        desc="""<p>Return a <b>new</b> list with every element of <code>lst</code> multiplied by 2.</p>""",
        example='''double_all([1, 2, 3])    # [2, 4, 6]
double_all([])           # []''',
        starter='''def double_all(lst):
    pass
''',
        solution='''def double_all(lst):
    if lst == []:
        return []
    return [lst[0] * 2] + double_all(lst[1:])
''',
        setup='',
        tests=[("double_all([1, 2, 3])", "[2, 4, 6]", False), ("double_all([])", "[]", False),
               ("double_all([-1, 0])", "[-2, 0]", True), ('double_all(["ab"])', "['abab']", True)],
    ),
    dict(
        id="digit-sum", title="Digit Sum", topic="Recursion", diff="Easy",
        recursive=True, fn="digit_sum",
        desc="""<p>Return the sum of the digits of a non-negative integer <code>n</code>.
Use <code>%</code> and <code>//</code>, not <code>str</code>.</p>""",
        example='''digit_sum(1234)    # 10
digit_sum(0)       # 0''',
        starter='''def digit_sum(n):
    pass
''',
        solution='''def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)
''',
        setup='',
        tests=[("digit_sum(1234)", "10", False), ("digit_sum(0)", "0", False),
               ("digit_sum(9)", "9", True), ("digit_sum(90807)", "24", True)],
    ),
    dict(
        id="countdown", title="Countdown List", topic="Recursion", diff="Easy",
        recursive=True, fn="countdown",
        desc="""<p>Return the list <code>[n, n-1, ..., 1]</code>. Return <code>[]</code> when <code>n &lt;= 0</code>.</p>""",
        example='''countdown(3)    # [3, 2, 1]
countdown(0)    # []''',
        starter='''def countdown(n):
    pass
''',
        solution='''def countdown(n):
    if n <= 0:
        return []
    return [n] + countdown(n - 1)
''',
        setup='',
        tests=[("countdown(3)", "[3, 2, 1]", False), ("countdown(0)", "[]", False),
               ("countdown(1)", "[1]", True), ("countdown(-2)", "[]", True)],
    ),
    dict(
        id="fib", title="Fibonacci", topic="Recursion", diff="Easy",
        recursive=True, fn="fib",
        desc="""<p>Return the <code>n</code>-th Fibonacci number, where <code>fib(0) = 0</code>,
<code>fib(1) = 1</code>, and <code>fib(n) = fib(n-1) + fib(n-2)</code>.</p>""",
        example='''fib(6)    # 8
fib(1)    # 1''',
        starter='''def fib(n):
    pass
''',
        solution='''def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
''',
        setup='',
        tests=[("fib(6)", "8", False), ("fib(1)", "1", False),
               ("fib(0)", "0", True), ("fib(15)", "610", True)],
    ),
    dict(
        id="biggest", title="Largest Element", topic="Recursion", diff="Medium",
        recursive=True, fn="biggest",
        desc="""<p>Return the largest element of a <b>non-empty</b> list. Don't use <code>max</code>.</p>
<p class="hint">The base case is a list of length 1, not an empty list.</p>""",
        example='''biggest([3, 9, 2])    # 9
biggest([-5])         # -5''',
        starter='''def biggest(lst):
    pass
''',
        solution='''def biggest(lst):
    if len(lst) == 1:
        return lst[0]
    rest = biggest(lst[1:])
    if lst[0] > rest:
        return lst[0]
    return rest
''',
        setup='',
        tests=[("biggest([3, 9, 2])", "9", False), ("biggest([-5])", "-5", False),
               ("biggest([-3, -1, -2])", "-1", True), ("biggest([4, 4, 1, 8])", "8", True)],
    ),
    dict(
        id="palindrome", title="Palindrome Check", topic="Recursion", diff="Medium",
        recursive=True, fn="is_palindrome",
        desc="""<p>Return <code>True</code> if <code>s</code> reads the same forwards and backwards.
The empty string and one-character strings are palindromes.</p>""",
        example='''is_palindrome("racecar")    # True
is_palindrome("ab")         # False''',
        starter='''def is_palindrome(s):
    pass
''',
        solution='''def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
''',
        setup='',
        tests=[('is_palindrome("racecar")', "True", False), ('is_palindrome("ab")', "False", False),
               ('is_palindrome("")', "True", True), ('is_palindrome("abba")', "True", True),
               ('is_palindrome("abca")', "False", True)],
    ),
    dict(
        id="no-vowels", title="Remove Vowels", topic="Recursion", diff="Medium",
        recursive=True, fn="no_vowels",
        desc="""<p>Return <code>s</code> with every vowel (<code>a e i o u</code>, upper or lower case) removed.</p>""",
        example='''no_vowels("Education")    # 'dctn'
no_vowels("")             # '' ''',
        starter='''def no_vowels(s):
    pass
''',
        solution='''def no_vowels(s):
    if s == "":
        return ""
    if s[0].lower() in "aeiou":
        return no_vowels(s[1:])
    return s[0] + no_vowels(s[1:])
''',
        setup='',
        tests=[('no_vowels("Education")', "'dctn'", False), ('no_vowels("")', "''", False),
               ('no_vowels("rhythm")', "'rhythm'", True), ('no_vowels("AEIOUaeiou x")', "' x'", True)],
    ),
    dict(
        id="find-index", title="Find Index", topic="Recursion", diff="Medium",
        recursive=True, fn="find",
        desc="""<p>Return the index of the first occurrence of <code>x</code> in <code>lst</code>,
or <code>-1</code> if it isn't there. Don't use <code>.index</code> or <code>in</code>.</p>
<p class="hint">If the recursive call on <code>lst[1:]</code> finds <code>x</code> at index <code>i</code>,
where is it in <code>lst</code>?</p>""",
        example='''find([5, 6, 7], 7)    # 2
find([5], 9)          # -1''',
        starter='''def find(lst, x):
    pass
''',
        solution='''def find(lst, x):
    if lst == []:
        return -1
    if lst[0] == x:
        return 0
    i = find(lst[1:], x)
    if i == -1:
        return -1
    return i + 1
''',
        setup='',
        tests=[("find([5, 6, 7], 7)", "2", False), ("find([5], 9)", "-1", False),
               ("find([], 1)", "-1", True), ("find([1, 2, 1], 1)", "0", True),
               ("find([3, 4, 5, 6], 6)", "3", True)],
    ),
    dict(
        id="is-sorted", title="Is Sorted", topic="Recursion", diff="Medium",
        recursive=True, fn="is_sorted",
        desc="""<p>Return <code>True</code> if <code>lst</code> is in non-decreasing order
(each element is <code>&lt;=</code> the next).</p>""",
        example='''is_sorted([1, 2, 2, 5])    # True
is_sorted([3, 1])          # False''',
        starter='''def is_sorted(lst):
    pass
''',
        solution='''def is_sorted(lst):
    if len(lst) <= 1:
        return True
    if lst[0] > lst[1]:
        return False
    return is_sorted(lst[1:])
''',
        setup='',
        tests=[("is_sorted([1, 2, 2, 5])", "True", False), ("is_sorted([3, 1])", "False", False),
               ("is_sorted([])", "True", True), ("is_sorted([1, 2, 3, 0])", "False", True),
               ("is_sorted([4])", "True", True)],
    ),
    dict(
        id="remove-all", title="Remove All", topic="Recursion", diff="Medium",
        recursive=True, fn="remove_all",
        desc="""<p>Return a new list with every occurrence of <code>x</code> removed from <code>lst</code>.</p>""",
        example='''remove_all([1, 2, 1, 3], 1)    # [2, 3]''',
        starter='''def remove_all(lst, x):
    pass
''',
        solution='''def remove_all(lst, x):
    if lst == []:
        return []
    rest = remove_all(lst[1:], x)
    if lst[0] == x:
        return rest
    return [lst[0]] + rest
''',
        setup='',
        tests=[("remove_all([1, 2, 1, 3], 1)", "[2, 3]", False), ("remove_all([], 1)", "[]", False),
               ("remove_all([1, 1], 1)", "[]", True), ('remove_all(["a", "b"], "c")', "['a', 'b']", True)],
    ),
    dict(
        id="binary", title="Binary String", topic="Recursion", diff="Medium",
        recursive=True, fn="binary",
        desc="""<p>Return the binary representation of a non-negative integer <code>n</code> as a string.
Don't use <code>bin</code> or <code>format</code>.</p>
<p class="hint">The last binary digit is <code>n % 2</code>. The rest is <code>binary(n // 2)</code>.</p>""",
        example='''binary(5)    # '101'
binary(0)    # '0' ''',
        starter='''def binary(n):
    pass
''',
        solution='''def binary(n):
    if n < 2:
        return str(n)
    return binary(n // 2) + str(n % 2)
''',
        setup='',
        tests=[("binary(5)", "'101'", False), ("binary(0)", "'0'", False),
               ("binary(1)", "'1'", True), ("binary(8)", "'1000'", True), ("binary(255)", "'11111111'", True)],
    ),
    dict(
        id="flatten", title="Flatten Nested Lists", topic="Recursion", diff="Hard",
        recursive=True, fn="flatten",
        desc="""<p>Elements of <code>lst</code> are numbers or lists, and those lists can be nested to any depth.
Return a flat list of all the numbers, left to right.</p>
<p class="hint"><code>type(v) == list</code> tells you whether an element is a list.</p>""",
        example='''flatten([1, [2, [3, 4]], 5])    # [1, 2, 3, 4, 5]
flatten([[], [[]]])             # []''',
        starter='''def flatten(lst):
    pass
''',
        solution='''def flatten(lst):
    if lst == []:
        return []
    first = lst[0]
    if type(first) == list:
        return flatten(first) + flatten(lst[1:])
    return [first] + flatten(lst[1:])
''',
        setup='',
        tests=[("flatten([1, [2, [3, 4]], 5])", "[1, 2, 3, 4, 5]", False), ("flatten([[], [[]]])", "[]", False),
               ("flatten([])", "[]", True), ("flatten([[[[7]]], 8])", "[7, 8]", True)],
    ),
    dict(
        id="sublists", title="All Sublists", topic="Recursion", diff="Hard",
        recursive=True, fn="sublists",
        desc="""<p>A sublist of <code>lst</code> keeps some (possibly none or all) of its elements, in order.
Return a list of every sublist of <code>lst</code>, in any order. From the course practice repo.</p>
<p class="hint">Every sublist of <code>['A', 'B', 'C']</code> either skips <code>'A'</code>
(those are exactly the sublists of <code>['B', 'C']</code>) or starts with <code>'A'</code> followed by one of them.
Without loops, you'll need a small recursive helper that puts <code>'A'</code> on the front of each list.</p>""",
        example='''sublists(["A", "B"])
# [[], ['B'], ['A'], ['A', 'B']]   (any order)''',
        starter='''def sublists(lst):
    pass
''',
        solution='''def add_front(x, lists):
    if lists == []:
        return []
    return [[x] + lists[0]] + add_front(x, lists[1:])


def sublists(lst):
    if lst == []:
        return [[]]
    rest = sublists(lst[1:])
    return rest + add_front(lst[0], rest)
''',
        setup='',
        tests=[('sorted(sublists(["A", "B"]))', "[[], ['A'], ['A', 'B'], ['B']]", False),
               ("sublists([])", "[[]]", False),
               ('sorted(sublists(["A", "B", "C"]))',
                "sorted([[], ['A'], ['B'], ['C'], ['A', 'B'], ['A', 'C'], ['B', 'C'], ['A', 'B', 'C']])", True),
               ("len(sublists([1, 2, 3, 4, 5]))", "32", True)],
    ),
]


# ------------------------------------------------------------ mock CBAs
# Written in the style of CBT 1: a short real-world story, one function,
# test cases listed, difficulty ramping Q1 -> Q3.

MOCK_TEST_NOTE = "<p class=\"hint\">Here are some test cases:</p>"

PROBLEMS += [
    # ---------------- Mock CBA 1
    dict(
        id="m1-rainfall", title="Total Rainfall", topic="Mock CBA", exam="Mock CBA 1", q=1, diff="Easy",
        recursive=True, fn="total_rainfall",
        desc="""<p>Your weather station records daily rainfall in millimetres as a list of numbers.
A reading of <code>-1</code> means the sensor failed that day, and it should be skipped.</p>
<p>Write a function <code>total_rainfall(readings)</code> that returns the total rainfall of all the valid readings.
An empty list has a total of <code>0</code>.</p>
<p>Your solution must be recursive.</p>""",
        example='''total_rainfall([3, 0, 5, -1, 2])    # returns 10
total_rainfall([-1, -1])            # returns 0
total_rainfall([])                  # returns 0''',
        starter='''def total_rainfall(readings):
    pass
''',
        solution='''def total_rainfall(readings):
    if readings == []:
        return 0
    if readings[0] == -1:
        return total_rainfall(readings[1:])
    return readings[0] + total_rainfall(readings[1:])
''',
        setup='',
        tests=[("total_rainfall([3, 0, 5, -1, 2])", "10", False), ("total_rainfall([-1, -1])", "0", False),
               ("total_rainfall([])", "0", False), ("total_rainfall([12])", "12", True),
               ("total_rainfall([0.5, -1, 1.5])", "2.0", True), ("total_rainfall([-1, 4, -1, 4])", "8", True)],
    ),
    dict(
        id="m1-low-stock", title="Low Stock Report", topic="Mock CBA", exam="Mock CBA 1", q=2, diff="Easy",
        recursive=False, fn="low_stock",
        desc="""<p>Widget Inc. tracks its warehouse with an <code>Inventory</code> class. The attribute
<code>self.stock</code> is a dictionary that maps an item name to how many of that item are on hand.</p>
<p>Complete the method <code>low_stock(self, threshold)</code>. It returns a list of the item names whose count
is <b>strictly less</b> than <code>threshold</code>, sorted alphabetically. If nothing is low, return an empty list.</p>""",
        example='''inv = Inventory()
inv.receive("bolts", 40)
inv.receive("nuts", 5)
inv.receive("gears", 12)
inv.receive("nuts", 3)        # nuts is now 8

inv.low_stock(10)    # returns ['nuts']
inv.low_stock(20)    # returns ['gears', 'nuts']
inv.low_stock(8)     # returns []''',
        starter='''class Inventory:
    def __init__(self):
        self.stock = {}     # item name -> count on hand

    def receive(self, item, count):
        self.stock[item] = self.stock.get(item, 0) + count

    def low_stock(self, threshold):
        pass
''',
        solution='''class Inventory:
    def __init__(self):
        self.stock = {}     # item name -> count on hand

    def receive(self, item, count):
        self.stock[item] = self.stock.get(item, 0) + count

    def low_stock(self, threshold):
        low = []
        for item in self.stock:
            if self.stock[item] < threshold:
                low.append(item)
        return sorted(low)
''',
        setup='''
def report(threshold):
    inv = Inventory()
    inv.receive("bolts", 40)
    inv.receive("nuts", 5)
    inv.receive("gears", 12)
    inv.receive("nuts", 3)
    return inv.low_stock(threshold)
''',
        tests=[("report(10)", "['nuts']", False), ("report(20)", "['gears', 'nuts']", False),
               ("report(8)", "[]", False), ("report(100)", "['bolts', 'gears', 'nuts']", True),
               ("Inventory().low_stock(5)", "[]", True), ("report(41)", "['bolts', 'gears', 'nuts']", True)],
    ),
    dict(
        id="m1-longest-word", title="Longest Word", topic="Mock CBA", exam="Mock CBA 1", q=3, diff="Medium",
        recursive=True, fn="longest_word",
        desc="""<p>A word game needs to find the longest word a player typed.</p>
<p>Write a function <code>longest_word(words)</code> that takes a <b>non-empty</b> list of strings and returns
the longest one. If several words tie for longest, return the one that appears <b>first</b>.</p>
<p>Your solution must be recursive. Do not use <code>max</code>.</p>""",
        example='''longest_word(["ox", "zebra", "cat"])      # returns 'zebra'
longest_word(["ab", "cd"])                # returns 'ab'
longest_word(["a", "bbb", "ccc", "dd"])   # returns 'bbb' ''',
        starter='''def longest_word(words):
    pass
''',
        solution='''def longest_word(words):
    if len(words) == 1:
        return words[0]
    rest = longest_word(words[1:])
    if len(words[0]) >= len(rest):
        return words[0]
    return rest
''',
        setup='',
        tests=[('longest_word(["ox", "zebra", "cat"])', "'zebra'", False), ('longest_word(["ab", "cd"])', "'ab'", False),
               ('longest_word(["a", "bbb", "ccc", "dd"])', "'bbb'", False), ('longest_word(["solo"])', "'solo'", True),
               ('longest_word(["hi", "a", "hello"])', "'hello'", True), ('longest_word(["", "", ""])', "''", True)],
    ),

    # ---------------- Mock CBA 2
    dict(
        id="m2-launch", title="Launch Countdown", topic="Mock CBA", exam="Mock CBA 2", q=1, diff="Easy",
        recursive=True, fn="launch",
        desc="""<p>Mission control reads a countdown before every launch.</p>
<p>Write a function <code>launch(n)</code> that takes a non-negative integer <code>n</code> and returns a string
counting down from <code>n</code> to <code>1</code>, separated by single spaces, followed by
<code>"Liftoff!"</code>. When <code>n</code> is <code>0</code>, return just <code>"Liftoff!"</code>.</p>
<p>Your solution must be recursive.</p>""",
        example='''launch(3)    # returns '3 2 1 Liftoff!'
launch(1)    # returns '1 Liftoff!'
launch(0)    # returns 'Liftoff!' ''',
        starter='''def launch(n):
    pass
''',
        solution='''def launch(n):
    if n == 0:
        return "Liftoff!"
    return str(n) + " " + launch(n - 1)
''',
        setup='',
        tests=[("launch(3)", "'3 2 1 Liftoff!'", False), ("launch(1)", "'1 Liftoff!'", False),
               ("launch(0)", "'Liftoff!'", False),
               ("launch(10)", "'10 9 8 7 6 5 4 3 2 1 Liftoff!'", True), ("launch(2)", "'2 1 Liftoff!'", True)],
    ),
    dict(
        id="m2-remove-artist", title="Remove an Artist", topic="Mock CBA", exam="Mock CBA 2", q=2, diff="Medium",
        recursive=False, fn="remove_artist",
        desc="""<p>A music app stores a <code>Playlist</code> as a list of <code>Song</code> objects in
<code>self.songs</code>.</p>
<p>Complete the method <code>remove_artist(self, artist)</code>. It removes <b>every</b> song by
<code>artist</code> from <code>self.songs</code> (the playlist itself changes), keeps the other songs in their
original order, and returns how many songs were removed. Artist names match exactly (case matters).</p>
<p class="hint">Careful: removing items from a list while looping over that same list skips elements.</p>""",
        example='''p = Playlist([Song("Hey Jude", "Beatles"), Song("Yesterday", "Beatles"),
              Song("Halo", "Beyonce"), Song("Help!", "Beatles")])
p.remove_artist("Beatles")          # returns 3
[s.title for s in p.songs]          # ['Halo']
p.remove_artist("Adele")            # returns 0''',
        starter='''class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist


class Playlist:
    def __init__(self, songs):
        self.songs = songs      # list of Song objects

    def remove_artist(self, artist):
        pass
''',
        solution='''class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist


class Playlist:
    def __init__(self, songs):
        self.songs = songs      # list of Song objects

    def remove_artist(self, artist):
        kept = []
        for song in self.songs:
            if song.artist != artist:
                kept.append(song)
        removed = len(self.songs) - len(kept)
        self.songs = kept
        return removed
''',
        setup='''
def pl(artist):
    p = Playlist([Song("Hey Jude", "Beatles"), Song("Yesterday", "Beatles"),
                  Song("Halo", "Beyonce"), Song("Help!", "Beatles")])
    n = p.remove_artist(artist)
    return (n, [s.title for s in p.songs])
''',
        tests=[('pl("Beatles")', "(3, ['Halo'])", False), ('pl("Adele")', "(0, ['Hey Jude', 'Yesterday', 'Halo', 'Help!'])", False),
               ('pl("Beyonce")', "(1, ['Hey Jude', 'Yesterday', 'Help!'])", True),
               ('pl("beatles")', "(0, ['Hey Jude', 'Yesterday', 'Halo', 'Help!'])", True),
               ('(lambda p: (p.remove_artist("X"), p.songs))(Playlist([]))', "(0, [])", True)],
    ),
    dict(
        id="m2-squash", title="Sticky Keyboard", topic="Mock CBA", exam="Mock CBA 2", q=3, diff="Medium",
        recursive=True, fn="squash",
        desc="""<p>A faulty keyboard sometimes repeats a key several times in a row.</p>
<p>Write a function <code>squash(s)</code> that returns <code>s</code> with every run of the same character
next to itself shortened to a single character. Characters that repeat but are not next to each other stay.</p>
<p>Your solution must be recursive.</p>""",
        example='''squash("aaabccd")    # returns 'abcd'
squash("aabbaa")     # returns 'aba'
squash("")           # returns '' ''',
        starter='''def squash(s):
    pass
''',
        solution='''def squash(s):
    if len(s) <= 1:
        return s
    if s[0] == s[1]:
        return squash(s[1:])
    return s[0] + squash(s[1:])
''',
        setup='',
        tests=[('squash("aaabccd")', "'abcd'", False), ('squash("aabbaa")', "'aba'", False), ('squash("")', "''", False),
               ('squash("abc")', "'abc'", True), ('squash("x")', "'x'", True), ('squash("zzzz")', "'z'", True),
               ('squash("hello  world")', "'helo world'", True)],
    ),

    # ---------------- Mock CBA 3
    dict(
        id="m3-num-digits", title="Counting Digits", topic="Mock CBA", exam="Mock CBA 3", q=1, diff="Easy",
        recursive=True, fn="num_digits",
        desc="""<p>A form needs to check how long an ID number is.</p>
<p>Write a function <code>num_digits(n)</code> that takes a non-negative integer and returns how many digits
it has. <code>0</code> has one digit. Do not convert <code>n</code> to a string; use <code>//</code>.</p>
<p>Your solution must be recursive.</p>""",
        example='''num_digits(12345)    # returns 5
num_digits(7)        # returns 1
num_digits(0)        # returns 1''',
        starter='''def num_digits(n):
    pass
''',
        solution='''def num_digits(n):
    if n < 10:
        return 1
    return 1 + num_digits(n // 10)
''',
        setup='',
        tests=[("num_digits(12345)", "5", False), ("num_digits(7)", "1", False), ("num_digits(0)", "1", False),
               ("num_digits(10)", "2", True), ("num_digits(1000000)", "7", True), ("num_digits(99)", "2", True)],
    ),
    dict(
        id="m3-by-year", title="Roster By Year", topic="Mock CBA", exam="Mock CBA 3", q=2, diff="Medium",
        recursive=False, fn="by_year",
        desc="""<p>A <code>Course</code> keeps its roster as a list of <code>Student</code> objects in
<code>self.students</code>. Each student has a <code>name</code> and a <code>year</code> (1 to 4).</p>
<p>Complete the method <code>by_year(self)</code>. It returns a dictionary that maps each year that appears
on the roster to a list of the names of students in that year, in roster order. Years with no students are
not included. An empty course returns <code>{}</code>.</p>""",
        example='''c = Course("CMSC 14100")
c.enroll(Student("Ana", 1))
c.enroll(Student("Ben", 2))
c.enroll(Student("Cy", 1))
c.by_year()    # returns {1: ['Ana', 'Cy'], 2: ['Ben']}''',
        starter='''class Student:
    def __init__(self, name, year):
        self.name = name
        self.year = year


class Course:
    def __init__(self, code):
        self.code = code
        self.students = []      # list of Student objects

    def enroll(self, student):
        self.students.append(student)

    def by_year(self):
        pass
''',
        solution='''class Student:
    def __init__(self, name, year):
        self.name = name
        self.year = year


class Course:
    def __init__(self, code):
        self.code = code
        self.students = []      # list of Student objects

    def enroll(self, student):
        self.students.append(student)

    def by_year(self):
        result = {}
        for s in self.students:
            if s.year not in result:
                result[s.year] = []
            result[s.year].append(s.name)
        return result
''',
        setup='''
def roster(pairs):
    c = Course("CMSC 14100")
    for name, year in pairs:
        c.enroll(Student(name, year))
    return c.by_year()
''',
        tests=[('roster([("Ana", 1), ("Ben", 2), ("Cy", 1)])', "{1: ['Ana', 'Cy'], 2: ['Ben']}", False),
               ("roster([])", "{}", False),
               ('roster([("Dee", 4)])', "{4: ['Dee']}", True),
               ('roster([("Al", 3), ("Bo", 3), ("Cal", 3)])', "{3: ['Al', 'Bo', 'Cal']}", True),
               ('roster([("Zed", 2), ("Amy", 2), ("Kai", 1)])', "{2: ['Zed', 'Amy'], 1: ['Kai']}", True)],
    ),
    dict(
        id="m3-merge", title="Merge Sorted Lists", topic="Mock CBA", exam="Mock CBA 3", q=3, diff="Medium",
        recursive=True, fn="merge_sorted",
        desc="""<p>Two sorted lists of exam scores need to be combined into one sorted list.</p>
<p>Write a function <code>merge_sorted(a, b)</code> that takes two lists of numbers, each already sorted from
smallest to largest, and returns a new list with all the numbers from both, sorted from smallest to largest.
Keep duplicates. Do not use <code>sort</code> or <code>sorted</code>.</p>
<p>Your solution must be recursive.</p>
<p class="hint">Compare the first elements of <code>a</code> and <code>b</code>. The smaller one goes first.</p>""",
        example='''merge_sorted([1, 4, 9], [2, 3, 10])    # returns [1, 2, 3, 4, 9, 10]
merge_sorted([], [5])                  # returns [5]
merge_sorted([1, 1], [1])              # returns [1, 1, 1]''',
        starter='''def merge_sorted(a, b):
    pass
''',
        solution='''def merge_sorted(a, b):
    if a == []:
        return b[:]
    if b == []:
        return a[:]
    if a[0] <= b[0]:
        return [a[0]] + merge_sorted(a[1:], b)
    return [b[0]] + merge_sorted(a, b[1:])
''',
        setup='',
        tests=[("merge_sorted([1, 4, 9], [2, 3, 10])", "[1, 2, 3, 4, 9, 10]", False),
               ("merge_sorted([], [5])", "[5]", False), ("merge_sorted([1, 1], [1])", "[1, 1, 1]", False),
               ("merge_sorted([], [])", "[]", True), ("merge_sorted([7, 8], [])", "[7, 8]", True),
               ("merge_sorted([5, 6, 7], [1, 2, 3])", "[1, 2, 3, 5, 6, 7]", True),
               ("merge_sorted([-3, 0, 2], [-5, 2, 9])", "[-5, -3, 0, 2, 2, 9]", True)],
    ),
]

PROBLEMS.append(dict(
    id="m4-busiest-task", title="Busiest Task", topic="Mock CBA", diff="Medium",
    recursive=False, fn="busiest_task",
    desc="""<p>A freelancer logs time with a <code>TimeLog</code> class. Each call to <code>log</code> appends a
<code>(task, minutes)</code> tuple to <code>self.entries</code>, and the same task can be logged many times.</p>
<p>Complete the method <code>busiest_task(self)</code>. It returns the task with the most <b>total</b> minutes.
If two tasks tie, return the one that was logged <b>first</b>. If nothing has been logged, return <code>None</code>.</p>""",
    example='''t = TimeLog()
t.log("email", 30)
t.log("coding", 50)
t.log("email", 25)      # email total: 55
t.busiest_task()        # returns 'email'
TimeLog().busiest_task()   # returns None''',
    starter='''class TimeLog:
    def __init__(self):
        self.entries = []       # list of (task, minutes) tuples

    def log(self, task, minutes):
        self.entries.append((task, minutes))

    def busiest_task(self):
        pass
''',
    solution='''class TimeLog:
    def __init__(self):
        self.entries = []       # list of (task, minutes) tuples

    def log(self, task, minutes):
        self.entries.append((task, minutes))

    def busiest_task(self):
        totals = {}
        order = []
        for task, minutes in self.entries:
            if task not in totals:
                totals[task] = 0
                order.append(task)
            totals[task] += minutes
        best = None
        for task in order:
            if best is None or totals[task] > totals[best]:
                best = task
        return best
''',
    setup='''
def busiest(entries):
    t = TimeLog()
    for task, minutes in entries:
        t.log(task, minutes)
    return t.busiest_task()
''',
    tests=[('busiest([("email", 30), ("coding", 50), ("email", 25)])', "'email'", False),
           ("busiest([])", "None", False),
           ('busiest([("a", 10), ("b", 10)])', "'a'", True),
           ('busiest([("b", 5), ("a", 20), ("b", 15)])', "'b'", True),
           ('busiest([("x", 1), ("y", 2), ("x", 2)])', "'x'", True),
           ('busiest([("solo", 0)])', "'solo'", True)],
))

# Each mock = 2 questions (class + recursion), 45 minutes, like the real CBA.
MOCKS = {
    "m1-low-stock": ("Mock CBA 1", 1), "m1-rainfall": ("Mock CBA 1", 2),
    "m3-by-year": ("Mock CBA 2", 1), "m1-longest-word": ("Mock CBA 2", 2),
    "m2-remove-artist": ("Mock CBA 3", 1), "m2-squash": ("Mock CBA 3", 2),
    "m4-busiest-task": ("Mock CBA 4", 1), "m3-merge": ("Mock CBA 4", 2),
}
_extra = []
for _p in PROBLEMS:
    if _p["id"] in MOCKS:
        _p["exam"], _p["q"] = MOCKS[_p["id"]]
        _p["topic"] = "Mock CBA"
    elif _p["topic"] == "Mock CBA":
        # leftover warm-ups join the regular recursion set
        _p["topic"] = "Recursion"
        _p.pop("exam", None); _p.pop("q", None)
        _extra.append(_p)
_rest = [p for p in PROBLEMS if p not in _extra]
_last_rec = max(i for i, p in enumerate(_rest) if p["topic"] == "Recursion")
_rest[_last_rec + 1:_last_rec + 1] = _extra
_mock = sorted([p for p in _rest if p["topic"] == "Mock CBA"], key=lambda p: (p["exam"], p["q"]))
PROBLEMS[:] = [p for p in _rest if p["topic"] != "Mock CBA"] + _mock

# ---------------- Mock CBA 5: homework-domain questions, like CBT 2 reusing HW5 images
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
PROBLEMS += [
    dict(
        id="m5-longest-song", title="Longest Song", topic="Mock CBA", exam="Mock CBA 5", q=1, diff="Medium",
        recursive=False, fn="longest_song",
        desc="""<p>This uses the <code>Duration</code>, <code>Song</code> and <code>Playlist</code> classes from
Homework 7 (trimmed down). Each <code>Song</code> has a <code>length</code>, which is a <code>Duration</code>.</p>
<p>Complete the method <code>Playlist.longest_song(self)</code>. It returns the <b>title</b> of the longest song
in the playlist. If several songs tie for longest, return the title of the one that appears <b>first</b>.
If the playlist is empty, return <code>None</code>. Do not modify the playlist.</p>
<p class="hint">Each test shows <code>(your result, the playlist's titles afterwards)</code> so it can check you didn't change the playlist.</p>""",
        example='''p = Playlist("road trip", [Song("Intro", "A", Duration(1, 5)),
                          Song("Epic", "B", Duration(7, 30)),
                          Song("Outro", "A", Duration(7, 30))])
p.longest_song()                  # Expected: 'Epic'
Playlist("empty", []).longest_song()   # Expected: None''',
        starter=_HW7 + '''
    def longest_song(self):
        pass
''',
        solution=_HW7 + '''
    def longest_song(self):
        best = None
        for song in self.songs:
            if best is None or song.length.in_seconds() > best.length.in_seconds():
                best = song
        if best is None:
            return None
        return best.title
''',
        setup='''
def ls(specs):
    songs = [Song(t, "X", Duration(m, s)) for t, m, s in specs]
    p = Playlist("p", songs)
    r = p.longest_song()
    return (r, [s.title for s in p.songs])
''',
        tests=[('ls([("Intro", 1, 5), ("Epic", 7, 30), ("Outro", 7, 30)])', "('Epic', ['Intro', 'Epic', 'Outro'])", False),
               ("ls([])", "(None, [])", False),
               ('ls([("a", 0, 59), ("b", 1, 0)])', "('b', ['a', 'b'])", True),
               ('ls([("only", 3, 3)])', "('only', ['only'])", True),
               ('ls([("x", 1, 59), ("y", 2, 0), ("z", 2, 0)])', "('y', ['x', 'y', 'z'])", True)],
    ),
    dict(
        id="m5-bright-pixels", title="Bright Pixels", topic="Mock CBA", exam="Mock CBA 5", q=2, diff="Medium",
        recursive=True, fn="bright_pixels",
        desc="""<p>As in Homework 5, a pixel is an <code>(r, g, b)</code> tuple of integers from 0 to 255, and a row
of an image is a list of pixels.</p>
<p>Write a function <code>bright_pixels(row, threshold)</code> that returns a list containing the
pixels of <code>row</code> whose brightness <code>r + g + b</code> is at least <code>threshold</code>,
in their original order. Do not modify the input row.</p>
<p class="hint">Each test shows <code>(your result, whether the input row is unchanged)</code>.</p>
<p>Your solution must be recursive.</p>""",
        example='''bright_pixels([(255, 255, 255), (0, 0, 0), (100, 100, 100)], 300)
# Expected: [(255, 255, 255), (100, 100, 100)]
bright_pixels([(10, 10, 10)], 31)    # Expected: []
bright_pixels([], 0)                 # Expected: []''',
        starter='''def bright_pixels(row, threshold):
    pass
''',
        solution='''def bright_pixels(row, threshold):
    if row == []:
        return []
    r, g, b = row[0]
    rest = bright_pixels(row[1:], threshold)
    if r + g + b >= threshold:
        return [row[0]] + rest
    return rest
''',
        setup='''
def bp(row, t):
    original = list(row)
    out = bright_pixels(row, t)
    return (out, row == original)
''',
        tests=[("bp([(255, 255, 255), (0, 0, 0), (100, 100, 100)], 300)", "([(255, 255, 255), (100, 100, 100)], True)", False),
               ("bp([(10, 10, 10)], 31)", "([], True)", False),
               ("bp([], 0)", "([], True)", False),
               ("bp([(10, 10, 10)], 30)", "([(10, 10, 10)], True)", True),
               ("bp([(0, 0, 0), (1, 0, 0), (0, 0, 2)], 1)", "([(1, 0, 0), (0, 0, 2)], True)", True),
               ("bp([(200, 0, 0), (0, 200, 0), (0, 0, 200)], 0)", "([(200, 0, 0), (0, 200, 0), (0, 0, 200)], True)", True)],
    ),
]

# ---------------- extra mock CBAs, one file per mock in new_mocks/
import pathlib as _pl, runpy as _rp
for _f in sorted(_pl.Path(__file__).parent.joinpath("new_mocks").glob("mock*.py"), key=lambda f: int("".join(c for c in f.stem if c.isdigit()) or 0)):
    try:
        PROBLEMS.extend(_rp.run_path(str(_f))["MOCK"])
    except Exception as _e:  # a mock still being written; build.py reports it
        import sys as _sys
        print(f"WARNING: skipped {_f.name}: {_e!r}", file=_sys.stderr)
