import json, os, subprocess, sys, sqlite3
HERE = os.path.dirname(os.path.abspath(__file__))  # run: python3 learn/src/build_lessons.py
seed = open(os.path.join(HERE, 'seed.sql')).read()
L = []
def py(id, title, body, task, starter, solution):
    out = subprocess.run([sys.executable, '-I', '-c', solution], capture_output=True, text=True, timeout=10)
    assert out.returncode == 0, (id, out.stderr)
    L.append(dict(id=id, track='Python', title=title, body=body, task=task, starter=starter, solution=solution, expect=out.stdout.strip()))
def sql(id, title, body, task, starter, solution, ordered=False):
    db = sqlite3.connect(':memory:'); db.executescript(seed); assert db.execute(solution).fetchall(), (id, 'returns no rows')
    L.append(dict(id=id, track='SQL', title=title, body=body, task=task, starter=starter, solution=solution, ordered=ordered))
def ai(id, title, body, q, options, answer, code=None, solution=None):
    d = dict(id=id, track='AI', title=title, body=body, quiz=dict(q=q, options=options, answer=answer))
    if code:
        out = subprocess.run([sys.executable, '-I', '-c', solution], capture_output=True, text=True, timeout=10); assert out.returncode == 0, (id, out.stderr)
        d.update(task=code[0], starter=code[1], solution=solution, expect=out.stdout.strip())
    L.append(d)

# ---------------- Python ----------------
py('py1','Variables and print',
 'A variable is a named box for a value. print() shows it. This is your daily cash position in three lines.',
 'Opening balance is 100000, receipts 75000, payments 50000. Print exactly: Closing balance: 125000',
 'opening = 100000\nreceipts = 75000\npayments = 50000\n# work out closing, then print it\n',
 'opening = 100000\nreceipts = 75000\npayments = 50000\nclosing = opening + receipts - payments\nprint("Closing balance:", closing)')
py('py2','Lists and loops',
 'A list holds many values in order. A for loop visits each one, like ticking down a bank statement line by line.',
 'Add up all amounts in txns with a loop and print the total.',
 'txns = [12500, 48000, 99000, 8800, 64000]\ntotal = 0\n# loop here\nprint(total)\n',
 'txns = [12500, 48000, 99000, 8800, 64000]\ntotal = 0\nfor t in txns:\n    total += t\nprint(total)')
py('py3','Decisions with if',
 'if / else lets code choose. Treasury example: anything above a threshold needs a second approval.',
 'For each amount, print "Large" if it is over 100000, otherwise "Normal". One word per line.',
 'amounts = [25000, 180000, 99000, 210000]\nfor a in amounts:\n    # decide here\n    pass\n',
 'amounts = [25000, 180000, 99000, 210000]\nfor a in amounts:\n    if a > 100000:\n        print("Large")\n    else:\n        print("Normal")')
py('py4','Functions',
 'A function packages logic you reuse, like an Excel formula you name once. def defines it, return gives back the answer.',
 'Write fx_convert(usd, rate) that returns usd × rate rounded to 2 decimals. Print fx_convert(1500, 83.2).',
 'def fx_convert(usd, rate):\n    # return the INR value\n    pass\n\nprint(fx_convert(1500, 83.2))\n',
 'def fx_convert(usd, rate):\n    return round(usd * rate, 2)\n\nprint(fx_convert(1500, 83.2))')
py('py5','Dictionaries',
 'A dictionary maps a key to a value, like a lookup table. Perfect for counting transactions per bank.',
 'Count how many transactions each bank has. Print each bank and count as "HDFC 2", in order of first appearance.',
 'banks = ["HDFC", "SBI", "HDFC", "ICICI", "SBI", "SBI"]\ncounts = {}\n# count here\nfor bank, n in counts.items():\n    print(bank, n)\n',
 'banks = ["HDFC", "SBI", "HDFC", "ICICI", "SBI", "SBI"]\ncounts = {}\nfor b in banks:\n    counts[b] = counts.get(b, 0) + 1\nfor bank, n in counts.items():\n    print(bank, n)')
py('py6','Parsing a statement line',
 'Bank statements arrive as text. This line is MT940-style: date 260104, C for credit, amount 125000,00 with a comma as decimal. String slicing pulls out the parts.',
 'From line, print the credit/debit mark and the amount as a number, like: C 125000.0',
 'line = ":61:2601040104C125000,00NTRF"\nbody = line[4:]  # drops ":61:"\n# the mark is the 11th character of body; the amount runs until "N"\n',
 'line = ":61:2601040104C125000,00NTRF"\nbody = line[4:]\nmark = body[10]\namount = float(body[11:body.index("N")].replace(",", "."))\nprint(mark, amount)')
py('py7','Reading a CSV',
 'The csv module reads comma-separated files, the format every bank and ERP can export. io.StringIO lets us practise with text instead of a file.',
 'Sum the amount of credit rows (type C) and print the total.',
 'import csv, io\ndata = """date,type,amount\n2026-12-01,C,25000\n2026-12-01,D,8800\n2026-12-02,C,125000\n2026-12-03,D,64000"""\ntotal = 0\nfor row in csv.DictReader(io.StringIO(data)):\n    pass  # add credits\nprint(total)\n',
 'import csv, io\ndata = """date,type,amount\n2026-12-01,C,25000\n2026-12-01,D,8800\n2026-12-02,C,125000\n2026-12-03,D,64000"""\ntotal = 0\nfor row in csv.DictReader(io.StringIO(data)):\n    if row["type"] == "C":\n        total += float(row["amount"])\nprint(total)')
py('py8','A tiny bank reconciliation',
 'Reconciliation = matching bank lines to ledger lines and listing what does not match. Sets make this fast: they keep unique items and can subtract.',
 'Print the bank references that are missing in the ledger, sorted, one per line.',
 'bank = ["REF1001", "REF1002", "REF1007", "REF1010"]\nledger = ["REF1001", "REF1010", "REF1002"]\n# find what is in bank but not in ledger\n',
 'bank = ["REF1001", "REF1002", "REF1007", "REF1010"]\nledger = ["REF1001", "REF1010", "REF1002"]\nfor r in sorted(set(bank) - set(ledger)):\n    print(r)')

# ---------------- SQL ----------------
S0 = 'Practice database: bank_txn (bank statement lines), ledger (your books), accounts. Sample data, made up.'
sql('sql1','SELECT the first rows', 'SELECT picks columns; FROM picks the table; LIMIT caps the rows. ' + S0,
 'Show all columns of the first 5 rows of bank_txn, by id.', 'SELECT * FROM bank_txn\n', 'SELECT * FROM bank_txn ORDER BY id LIMIT 5', True)
sql('sql2','Filter with WHERE', 'WHERE keeps only rows that match, like an Excel filter.',
 'Show id, counterparty and amount of credits (dr_cr = \'C\') above 50000.', 'SELECT id, counterparty, amount\nFROM bank_txn\n', "SELECT id, counterparty, amount FROM bank_txn WHERE dr_cr = 'C' AND amount > 50000")
sql('sql3','Sort with ORDER BY', 'ORDER BY sorts; DESC means biggest first. Combine with LIMIT for a top-N list.',
 'Top 5 debits by amount: id, counterparty, amount, biggest first.', 'SELECT id, counterparty, amount\nFROM bank_txn\nWHERE dr_cr = \'D\'\n', "SELECT id, counterparty, amount FROM bank_txn WHERE dr_cr = 'D' ORDER BY amount DESC, id LIMIT 5", True)
sql('sql4','Totals with GROUP BY', 'GROUP BY collapses rows into groups; SUM, COUNT and AVG work per group. This is a pivot table in one line.',
 'Total amount and number of lines per bank. Columns: bank, total, lines.', 'SELECT bank, SUM(amount) AS total\nFROM bank_txn\n', 'SELECT bank, SUM(amount) AS total, COUNT(*) AS lines FROM bank_txn GROUP BY bank')
sql('sql5','Filter groups with HAVING', 'WHERE filters rows before grouping; HAVING filters groups after.',
 'Counterparties whose total exceeds 300000. Columns: counterparty, total.', 'SELECT counterparty, SUM(amount) AS total\nFROM bank_txn\nGROUP BY counterparty\n', 'SELECT counterparty, SUM(amount) AS total FROM bank_txn GROUP BY counterparty HAVING SUM(amount) > 300000')
sql('sql6','JOIN two tables', 'JOIN lines up rows from two tables on a shared column, like VLOOKUP.',
 'Total ledger amount per account name. Columns: name, total.', 'SELECT a.name, SUM(l.amount) AS total\nFROM ledger l\nJOIN accounts a ON ...\n', 'SELECT a.name, SUM(l.amount) AS total FROM ledger l JOIN accounts a ON a.account = l.account GROUP BY a.name')
sql('sql7','Find unmatched lines with LEFT JOIN', 'LEFT JOIN keeps every row from the left table; where no match exists, the right side is NULL. That is how you find bank lines missing from the books.',
 'Bank lines with no ledger entry for the same ref. Columns: id, ref, amount.', 'SELECT b.id, b.ref, b.amount\nFROM bank_txn b\nLEFT JOIN ledger l ON l.ref = b.ref\n', 'SELECT b.id, b.ref, b.amount FROM bank_txn b LEFT JOIN ledger l ON l.ref = b.ref WHERE l.ref IS NULL')
sql('sql8','Amount mismatches', 'Matching refs is half a recon; amounts must agree too. Join, then compare.',
 'Refs present in both tables where the amounts differ. Columns: ref, bank_amount, ledger_amount.', 'SELECT b.ref, b.amount AS bank_amount, l.amount AS ledger_amount\nFROM bank_txn b\nJOIN ledger l ON l.ref = b.ref\n', 'SELECT b.ref, b.amount AS bank_amount, l.amount AS ledger_amount FROM bank_txn b JOIN ledger l ON l.ref = b.ref WHERE b.amount <> l.amount')

# ---------------- AI ----------------
ai('ai1','Rules vs learning','Classic software follows rules you write ("flag payments over ₹1 lakh"). Machine learning finds the rule from examples: show it past payments marked fraud or fine, and it learns where the line is. Learning beats rules when the pattern is fuzzy or keeps changing.',
 'Which task suits machine learning better than a fixed rule?', ['Converting USD to INR at a given rate','Spotting unusual vendor payments from past patterns','Adding up a column of numbers'], 1,
 ('From past flagged amounts, "learn" a threshold: print the smallest flagged amount.', 'flagged = [180000, 210000, 150500]\nnormal = [25000, 48000, 99000]\n# the learned threshold is the smallest flagged amount\n'),
 'flagged = [180000, 210000, 150500]\nnormal = [25000, 48000, 99000]\nprint(min(flagged))')
ai('ai2','A model is a fitted line','The simplest model is a straight line through past data: y = a + b·x. "Training" means finding a and b that fit best (least squares). Then you plug in a new x to predict. Cash forecasting often starts exactly here.',
 'What does training a model mean?', ['Writing more if-statements','Choosing parameters that best fit past data','Collecting more spreadsheets'], 1,
 ('Fit a line to daily balances (day 1–5) and print the predicted balance for day 6, rounded to the nearest whole number.', 'days = [1, 2, 3, 4, 5]\nbal = [100, 104, 109, 113, 118]  # in ₹ thousand\n# slope b = cov(x,y)/var(x); a = mean(y) - b*mean(x)\n'),
 'days = [1, 2, 3, 4, 5]\nbal = [100, 104, 109, 113, 118]\nmx = sum(days)/5; my = sum(bal)/5\nb = sum((x-mx)*(y-my) for x, y in zip(days, bal)) / sum((x-mx)**2 for x in days)\na = my - b*mx\nprint(round(a + b*6))')
ai('ai3','Train, test, overfit','You judge a model on data it has never seen (the test set). A model that memorises its training data looks perfect there and fails on new data: overfitting. Like a student who memorised last year\'s paper.',
 'A model scores 99% on training data and 60% on new data. What happened?', ['Underfitting','Overfitting','Perfect generalisation'], 1)
ai('ai4','Precision and recall','For "is this a duplicate payment?" you care about two things. Precision: of the ones flagged, how many were really duplicates? Recall: of all real duplicates, how many were caught? Raising one usually lowers the other.',
 'Missing real duplicates costs money. Which metric must be high?', ['Recall','Precision','Neither'], 0,
 ('Compute precision and recall, rounded to 2 decimals, and print them on one line separated by a space, like: 0.5 0.4', 'flagged = {"P1", "P2", "P3", "P4"}\nreal = {"P1", "P2", "P3", "P5", "P6"}\n# true positives = flagged AND real\n'),
 'flagged = {"P1", "P2", "P3", "P4"}\nreal = {"P1", "P2", "P3", "P5", "P6"}\ntp = len(flagged & real)\nprint(round(tp/len(flagged), 2), round(tp/len(real), 2))')
ai('ai5','How LLMs work','A large language model reads text as tokens (pieces of words) and predicts the next token, again and again. It learned patterns from huge amounts of text. It has a context window: it only "sees" what fits in that window. It can sound confident and still be wrong, so you check facts.',
 'What does an LLM fundamentally do?', ['Looks answers up in a database','Predicts the next token from patterns it learned','Runs your Excel formulas'], 1)
ai('ai6','Prompting well','Good prompts give: the role or goal, the context (your data, your audience), an example of the output you want, and the format. "Summarise" is weak; "Summarise this bank recon for a CFO in 5 bullets, flag items over ₹1 lakh" is strong.',
 'Which prompt is strongest?', ['Explain treasury','Write about cash','You are a treasury analyst. Using the table below, list the 3 largest unmatched items for my manager as bullets.'], 2)
ai('ai7','Embeddings and RAG','An embedding turns text into a list of numbers so that similar meanings sit close together. RAG (retrieval-augmented generation) finds the most similar documents to a question and hands them to the LLM, so it answers from your documents instead of memory.',
 'Why use RAG?', ['To make the model smaller','To ground answers in your own documents','To avoid using any data'], 1,
 ('Print the cosine similarity of a and b, rounded to 3 decimals.', 'import math\na = [0.2, 0.8, 0.1]\nb = [0.25, 0.7, 0.05]\n# cos = dot(a,b) / (|a| * |b|)\n'),
 'import math\na = [0.2, 0.8, 0.1]\nb = [0.25, 0.7, 0.05]\ndot = sum(x*y for x, y in zip(a, b))\nprint(round(dot / (math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))), 3))')
ai('ai8','Agents and tools','An agent is an LLM in a loop: decide the next step, call a tool (search, calculator, your ERP), read the result, repeat until done. The tools do the real work; the model decides which to use. Guardrails decide what it may never do alone, like sending a payment.',
 'In an agent, what does the model mainly do?', ['Stores all the data','Chooses the next tool and step','Replaces every tool'], 1,
 ('Simulate one agent step: pick the tool whose keyword appears in the task and print its name.', 'tools = {"fx": "convert", "recon": "match", "forecast": "predict"}\ntask = "please match today\'s bank lines"\n# print the tool name whose keyword is in task\n'),
 'tools = {"fx": "convert", "recon": "match", "forecast": "predict"}\ntask = "please match today\'s bank lines"\nfor name, kw in tools.items():\n    if kw in task:\n        print(name)')

COURSES = [['Python for Everybody (free)', 'https://www.py4e.com/'], ['SQLBolt interactive SQL', 'https://sqlbolt.com/'],
  ['Google Machine Learning Crash Course', 'https://developers.google.com/machine-learning/crash-course'],
  ['Hugging Face LLM Course', 'https://huggingface.co/learn'], ['Andrej Karpathy: Neural Networks, Zero to Hero', 'https://karpathy.ai/zero-to-hero.html']]
js = '// AURA Learn: lessons written for AURA. Sample data is made up.\nwindow.AURA_LESSONS = ' + json.dumps(L, ensure_ascii=False, indent=0) + ';\nwindow.AURA_SQL_SEED = ' + json.dumps(seed) + ';\nwindow.AURA_COURSES = ' + json.dumps(COURSES) + ';\n'
js = js.replace('</', '<\\/')
open(os.path.join(HERE, '..', 'lessons.js'), 'w').write(js)
print(len(L), 'lessons;', sum(1 for l in L if l['track']=='Python'), 'py', sum(1 for l in L if l['track']=='SQL'), 'sql', sum(1 for l in L if l['track']=='AI'), 'ai')
for l in L:
    if 'expect' in l: print(l['id'], repr(l['expect'])[:60])
