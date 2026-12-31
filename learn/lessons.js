// AURA Learn: lessons written for AURA. Sample data is made up.
window.AURA_LESSONS = [
{
"id": "py1",
"track": "Python",
"title": "Variables and print",
"body": "A variable is a named box for a value. print() shows it. This is your daily cash position in three lines.",
"task": "Opening balance is 100000, receipts 75000, payments 50000. Print exactly: Closing balance: 125000",
"starter": "opening = 100000\nreceipts = 75000\npayments = 50000\n# work out closing, then print it\n",
"solution": "opening = 100000\nreceipts = 75000\npayments = 50000\nclosing = opening + receipts - payments\nprint(\"Closing balance:\", closing)",
"expect": "Closing balance: 125000"
},
{
"id": "py2",
"track": "Python",
"title": "Lists and loops",
"body": "A list holds many values in order. A for loop visits each one, like ticking down a bank statement line by line.",
"task": "Add up all amounts in txns with a loop and print the total.",
"starter": "txns = [12500, 48000, 99000, 8800, 64000]\ntotal = 0\n# loop here\nprint(total)\n",
"solution": "txns = [12500, 48000, 99000, 8800, 64000]\ntotal = 0\nfor t in txns:\n    total += t\nprint(total)",
"expect": "232300"
},
{
"id": "py3",
"track": "Python",
"title": "Decisions with if",
"body": "if / else lets code choose. Treasury example: anything above a threshold needs a second approval.",
"task": "For each amount, print \"Large\" if it is over 100000, otherwise \"Normal\". One word per line.",
"starter": "amounts = [25000, 180000, 99000, 210000]\nfor a in amounts:\n    # decide here\n    pass\n",
"solution": "amounts = [25000, 180000, 99000, 210000]\nfor a in amounts:\n    if a > 100000:\n        print(\"Large\")\n    else:\n        print(\"Normal\")",
"expect": "Normal\nLarge\nNormal\nLarge"
},
{
"id": "py4",
"track": "Python",
"title": "Functions",
"body": "A function packages logic you reuse, like an Excel formula you name once. def defines it, return gives back the answer.",
"task": "Write fx_convert(usd, rate) that returns usd × rate rounded to 2 decimals. Print fx_convert(1500, 83.2).",
"starter": "def fx_convert(usd, rate):\n    # return the INR value\n    pass\n\nprint(fx_convert(1500, 83.2))\n",
"solution": "def fx_convert(usd, rate):\n    return round(usd * rate, 2)\n\nprint(fx_convert(1500, 83.2))",
"expect": "124800.0"
},
{
"id": "py5",
"track": "Python",
"title": "Dictionaries",
"body": "A dictionary maps a key to a value, like a lookup table. Perfect for counting transactions per bank.",
"task": "Count how many transactions each bank has. Print each bank and count as \"HDFC 2\", in order of first appearance.",
"starter": "banks = [\"HDFC\", \"SBI\", \"HDFC\", \"ICICI\", \"SBI\", \"SBI\"]\ncounts = {}\n# count here\nfor bank, n in counts.items():\n    print(bank, n)\n",
"solution": "banks = [\"HDFC\", \"SBI\", \"HDFC\", \"ICICI\", \"SBI\", \"SBI\"]\ncounts = {}\nfor b in banks:\n    counts[b] = counts.get(b, 0) + 1\nfor bank, n in counts.items():\n    print(bank, n)",
"expect": "HDFC 2\nSBI 3\nICICI 1"
},
{
"id": "py6",
"track": "Python",
"title": "Parsing a statement line",
"body": "Bank statements arrive as text. This line is MT940-style: date 260104, C for credit, amount 125000,00 with a comma as decimal. String slicing pulls out the parts.",
"task": "From line, print the credit/debit mark and the amount as a number, like: C 125000.0",
"starter": "line = \":61:2601040104C125000,00NTRF\"\nbody = line[4:]  # drops \":61:\"\n# the mark is the 11th character of body; the amount runs until \"N\"\n",
"solution": "line = \":61:2601040104C125000,00NTRF\"\nbody = line[4:]\nmark = body[10]\namount = float(body[11:body.index(\"N\")].replace(\",\", \".\"))\nprint(mark, amount)",
"expect": "C 125000.0"
},
{
"id": "py7",
"track": "Python",
"title": "Reading a CSV",
"body": "The csv module reads comma-separated files, the format every bank and ERP can export. io.StringIO lets us practise with text instead of a file.",
"task": "Sum the amount of credit rows (type C) and print the total.",
"starter": "import csv, io\ndata = \"\"\"date,type,amount\n2026-12-01,C,25000\n2026-12-01,D,8800\n2026-12-02,C,125000\n2026-12-03,D,64000\"\"\"\ntotal = 0\nfor row in csv.DictReader(io.StringIO(data)):\n    pass  # add credits\nprint(total)\n",
"solution": "import csv, io\ndata = \"\"\"date,type,amount\n2026-12-01,C,25000\n2026-12-01,D,8800\n2026-12-02,C,125000\n2026-12-03,D,64000\"\"\"\ntotal = 0\nfor row in csv.DictReader(io.StringIO(data)):\n    if row[\"type\"] == \"C\":\n        total += float(row[\"amount\"])\nprint(total)",
"expect": "150000.0"
},
{
"id": "py8",
"track": "Python",
"title": "A tiny bank reconciliation",
"body": "Reconciliation = matching bank lines to ledger lines and listing what does not match. Sets make this fast: they keep unique items and can subtract.",
"task": "Print the bank references that are missing in the ledger, sorted, one per line.",
"starter": "bank = [\"REF1001\", \"REF1002\", \"REF1007\", \"REF1010\"]\nledger = [\"REF1001\", \"REF1010\", \"REF1002\"]\n# find what is in bank but not in ledger\n",
"solution": "bank = [\"REF1001\", \"REF1002\", \"REF1007\", \"REF1010\"]\nledger = [\"REF1001\", \"REF1010\", \"REF1002\"]\nfor r in sorted(set(bank) - set(ledger)):\n    print(r)",
"expect": "REF1007"
},
{
"id": "sql1",
"track": "SQL",
"title": "SELECT the first rows",
"body": "SELECT picks columns; FROM picks the table; LIMIT caps the rows. Practice database: bank_txn (bank statement lines), ledger (your books), accounts. Sample data, made up.",
"task": "Show all columns of the first 5 rows of bank_txn, by id.",
"starter": "SELECT * FROM bank_txn\n",
"solution": "SELECT * FROM bank_txn ORDER BY id LIMIT 5",
"ordered": true
},
{
"id": "sql2",
"track": "SQL",
"title": "Filter with WHERE",
"body": "WHERE keeps only rows that match, like an Excel filter.",
"task": "Show id, counterparty and amount of credits (dr_cr = 'C') above 50000.",
"starter": "SELECT id, counterparty, amount\nFROM bank_txn\n",
"solution": "SELECT id, counterparty, amount FROM bank_txn WHERE dr_cr = 'C' AND amount > 50000",
"ordered": false
},
{
"id": "sql3",
"track": "SQL",
"title": "Sort with ORDER BY",
"body": "ORDER BY sorts; DESC means biggest first. Combine with LIMIT for a top-N list.",
"task": "Top 5 debits by amount: id, counterparty, amount, biggest first.",
"starter": "SELECT id, counterparty, amount\nFROM bank_txn\nWHERE dr_cr = 'D'\n",
"solution": "SELECT id, counterparty, amount FROM bank_txn WHERE dr_cr = 'D' ORDER BY amount DESC, id LIMIT 5",
"ordered": true
},
{
"id": "sql4",
"track": "SQL",
"title": "Totals with GROUP BY",
"body": "GROUP BY collapses rows into groups; SUM, COUNT and AVG work per group. This is a pivot table in one line.",
"task": "Total amount and number of lines per bank. Columns: bank, total, lines.",
"starter": "SELECT bank, SUM(amount) AS total\nFROM bank_txn\n",
"solution": "SELECT bank, SUM(amount) AS total, COUNT(*) AS lines FROM bank_txn GROUP BY bank",
"ordered": false
},
{
"id": "sql5",
"track": "SQL",
"title": "Filter groups with HAVING",
"body": "WHERE filters rows before grouping; HAVING filters groups after.",
"task": "Counterparties whose total exceeds 300000. Columns: counterparty, total.",
"starter": "SELECT counterparty, SUM(amount) AS total\nFROM bank_txn\nGROUP BY counterparty\n",
"solution": "SELECT counterparty, SUM(amount) AS total FROM bank_txn GROUP BY counterparty HAVING SUM(amount) > 300000",
"ordered": false
},
{
"id": "sql6",
"track": "SQL",
"title": "JOIN two tables",
"body": "JOIN lines up rows from two tables on a shared column, like VLOOKUP.",
"task": "Total ledger amount per account name. Columns: name, total.",
"starter": "SELECT a.name, SUM(l.amount) AS total\nFROM ledger l\nJOIN accounts a ON ...\n",
"solution": "SELECT a.name, SUM(l.amount) AS total FROM ledger l JOIN accounts a ON a.account = l.account GROUP BY a.name",
"ordered": false
},
{
"id": "sql7",
"track": "SQL",
"title": "Find unmatched lines with LEFT JOIN",
"body": "LEFT JOIN keeps every row from the left table; where no match exists, the right side is NULL. That is how you find bank lines missing from the books.",
"task": "Bank lines with no ledger entry for the same ref. Columns: id, ref, amount.",
"starter": "SELECT b.id, b.ref, b.amount\nFROM bank_txn b\nLEFT JOIN ledger l ON l.ref = b.ref\n",
"solution": "SELECT b.id, b.ref, b.amount FROM bank_txn b LEFT JOIN ledger l ON l.ref = b.ref WHERE l.ref IS NULL",
"ordered": false
},
{
"id": "sql8",
"track": "SQL",
"title": "Amount mismatches",
"body": "Matching refs is half a recon; amounts must agree too. Join, then compare.",
"task": "Refs present in both tables where the amounts differ. Columns: ref, bank_amount, ledger_amount.",
"starter": "SELECT b.ref, b.amount AS bank_amount, l.amount AS ledger_amount\nFROM bank_txn b\nJOIN ledger l ON l.ref = b.ref\n",
"solution": "SELECT b.ref, b.amount AS bank_amount, l.amount AS ledger_amount FROM bank_txn b JOIN ledger l ON l.ref = b.ref WHERE b.amount <> l.amount",
"ordered": false
},
{
"id": "ai1",
"track": "AI",
"title": "Rules vs learning",
"body": "Classic software follows rules you write (\"flag payments over ₹1 lakh\"). Machine learning finds the rule from examples: show it past payments marked fraud or fine, and it learns where the line is. Learning beats rules when the pattern is fuzzy or keeps changing.",
"quiz": {
"q": "Which task suits machine learning better than a fixed rule?",
"options": [
"Converting USD to INR at a given rate",
"Spotting unusual vendor payments from past patterns",
"Adding up a column of numbers"
],
"answer": 1
},
"task": "From past flagged amounts, \"learn\" a threshold: print the smallest flagged amount.",
"starter": "flagged = [180000, 210000, 150500]\nnormal = [25000, 48000, 99000]\n# the learned threshold is the smallest flagged amount\n",
"solution": "flagged = [180000, 210000, 150500]\nnormal = [25000, 48000, 99000]\nprint(min(flagged))",
"expect": "150500"
},
{
"id": "ai2",
"track": "AI",
"title": "A model is a fitted line",
"body": "The simplest model is a straight line through past data: y = a + b·x. \"Training\" means finding a and b that fit best (least squares). Then you plug in a new x to predict. Cash forecasting often starts exactly here.",
"quiz": {
"q": "What does training a model mean?",
"options": [
"Writing more if-statements",
"Choosing parameters that best fit past data",
"Collecting more spreadsheets"
],
"answer": 1
},
"task": "Fit a line to daily balances (day 1–5) and print the predicted balance for day 6, rounded to the nearest whole number.",
"starter": "days = [1, 2, 3, 4, 5]\nbal = [100, 104, 109, 113, 118]  # in ₹ thousand\n# slope b = cov(x,y)/var(x); a = mean(y) - b*mean(x)\n",
"solution": "days = [1, 2, 3, 4, 5]\nbal = [100, 104, 109, 113, 118]\nmx = sum(days)/5; my = sum(bal)/5\nb = sum((x-mx)*(y-my) for x, y in zip(days, bal)) / sum((x-mx)**2 for x in days)\na = my - b*mx\nprint(round(a + b*6))",
"expect": "122"
},
{
"id": "ai3",
"track": "AI",
"title": "Train, test, overfit",
"body": "You judge a model on data it has never seen (the test set). A model that memorises its training data looks perfect there and fails on new data: overfitting. Like a student who memorised last year's paper.",
"quiz": {
"q": "A model scores 99% on training data and 60% on new data. What happened?",
"options": [
"Underfitting",
"Overfitting",
"Perfect generalisation"
],
"answer": 1
}
},
{
"id": "ai4",
"track": "AI",
"title": "Precision and recall",
"body": "For \"is this a duplicate payment?\" you care about two things. Precision: of the ones flagged, how many were really duplicates? Recall: of all real duplicates, how many were caught? Raising one usually lowers the other.",
"quiz": {
"q": "Missing real duplicates costs money. Which metric must be high?",
"options": [
"Recall",
"Precision",
"Neither"
],
"answer": 0
},
"task": "Compute precision and recall, rounded to 2 decimals, and print them on one line separated by a space, like: 0.5 0.4",
"starter": "flagged = {\"P1\", \"P2\", \"P3\", \"P4\"}\nreal = {\"P1\", \"P2\", \"P3\", \"P5\", \"P6\"}\n# true positives = flagged AND real\n",
"solution": "flagged = {\"P1\", \"P2\", \"P3\", \"P4\"}\nreal = {\"P1\", \"P2\", \"P3\", \"P5\", \"P6\"}\ntp = len(flagged & real)\nprint(round(tp/len(flagged), 2), round(tp/len(real), 2))",
"expect": "0.75 0.6"
},
{
"id": "ai5",
"track": "AI",
"title": "How LLMs work",
"body": "A large language model reads text as tokens (pieces of words) and predicts the next token, again and again. It learned patterns from huge amounts of text. It has a context window: it only \"sees\" what fits in that window. It can sound confident and still be wrong, so you check facts.",
"quiz": {
"q": "What does an LLM fundamentally do?",
"options": [
"Looks answers up in a database",
"Predicts the next token from patterns it learned",
"Runs your Excel formulas"
],
"answer": 1
}
},
{
"id": "ai6",
"track": "AI",
"title": "Prompting well",
"body": "Good prompts give: the role or goal, the context (your data, your audience), an example of the output you want, and the format. \"Summarise\" is weak; \"Summarise this bank recon for a CFO in 5 bullets, flag items over ₹1 lakh\" is strong.",
"quiz": {
"q": "Which prompt is strongest?",
"options": [
"Explain treasury",
"Write about cash",
"You are a treasury analyst. Using the table below, list the 3 largest unmatched items for my manager as bullets."
],
"answer": 2
}
},
{
"id": "ai7",
"track": "AI",
"title": "Embeddings and RAG",
"body": "An embedding turns text into a list of numbers so that similar meanings sit close together. RAG (retrieval-augmented generation) finds the most similar documents to a question and hands them to the LLM, so it answers from your documents instead of memory.",
"quiz": {
"q": "Why use RAG?",
"options": [
"To make the model smaller",
"To ground answers in your own documents",
"To avoid using any data"
],
"answer": 1
},
"task": "Print the cosine similarity of a and b, rounded to 3 decimals.",
"starter": "import math\na = [0.2, 0.8, 0.1]\nb = [0.25, 0.7, 0.05]\n# cos = dot(a,b) / (|a| * |b|)\n",
"solution": "import math\na = [0.2, 0.8, 0.1]\nb = [0.25, 0.7, 0.05]\ndot = sum(x*y for x, y in zip(a, b))\nprint(round(dot / (math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))), 3))",
"expect": "0.994"
},
{
"id": "ai8",
"track": "AI",
"title": "Agents and tools",
"body": "An agent is an LLM in a loop: decide the next step, call a tool (search, calculator, your ERP), read the result, repeat until done. The tools do the real work; the model decides which to use. Guardrails decide what it may never do alone, like sending a payment.",
"quiz": {
"q": "In an agent, what does the model mainly do?",
"options": [
"Stores all the data",
"Chooses the next tool and step",
"Replaces every tool"
],
"answer": 1
},
"task": "Simulate one agent step: pick the tool whose keyword appears in the task and print its name.",
"starter": "tools = {\"fx\": \"convert\", \"recon\": \"match\", \"forecast\": \"predict\"}\ntask = \"please match today's bank lines\"\n# print the tool name whose keyword is in task\n",
"solution": "tools = {\"fx\": \"convert\", \"recon\": \"match\", \"forecast\": \"predict\"}\ntask = \"please match today's bank lines\"\nfor name, kw in tools.items():\n    if kw in task:\n        print(name)",
"expect": "recon"
}
];
window.AURA_SQL_SEED = "CREATE TABLE accounts(account TEXT PRIMARY KEY, name TEXT, type TEXT);\nINSERT INTO accounts VALUES ('1100','Receivables','Asset'),('5100','Vendor payments','Expense'),('5200','Operating expenses','Expense');\nCREATE TABLE bank_txn(id INTEGER PRIMARY KEY, txn_date TEXT, bank TEXT, ref TEXT, counterparty TEXT, amount REAL, dr_cr TEXT);\nCREATE TABLE ledger(id INTEGER PRIMARY KEY, post_date TEXT, account TEXT, ref TEXT, amount REAL);\nINSERT INTO bank_txn VALUES (1,'2026-12-02','ICICI','REF1001','Vendor B',125000,'D'),(2,'2026-12-03','SBI','REF1002','Customer X',48000,'C'),(3,'2026-12-04','Axis','REF1003','Customer Y',180000,'C'),(4,'2026-12-05','HDFC','REF1004','Payroll',12500,'D'),(5,'2026-12-06','ICICI','REF1005','Rent',25000,'D'),(6,'2026-12-07','SBI','REF1006','Tax',64000,'D'),(7,'2026-12-08','Axis','REF1007','Customer Z',25000,'C'),(8,'2026-12-09','HDFC','REF1008','Vendor A',125000,'D'),(9,'2026-12-10','ICICI','REF1009','Vendor B',8800,'D'),(10,'2026-12-11','SBI','REF1010','Customer X',12500,'C'),(11,'2026-12-12','Axis','REF1011','Customer Y',64000,'C'),(12,'2026-12-13','HDFC','REF1012','Payroll',75500,'D'),(13,'2026-12-14','ICICI','REF1013','Rent',12500,'D'),(14,'2026-12-15','SBI','REF1014','Tax',25000,'D'),(15,'2026-12-16','Axis','REF1015','Customer Z',180000,'C'),(16,'2026-12-17','HDFC','REF1016','Vendor A',180000,'D'),(17,'2026-12-18','ICICI','REF1017','Vendor B',25000,'D'),(18,'2026-12-19','SBI','REF1018','Customer X',75500,'C'),(19,'2026-12-20','Axis','REF1019','Customer Y',25000,'C'),(20,'2026-12-21','HDFC','REF1020','Payroll',64000,'D'),(21,'2026-12-22','ICICI','REF1021','Rent',180000,'D'),(22,'2026-12-23','SBI','REF1022','Tax',12500,'D'),(23,'2026-12-24','Axis','REF1023','Customer Z',8800,'C'),(24,'2026-12-25','HDFC','REF1024','Vendor A',25000,'D'),(25,'2026-12-26','ICICI','REF1025','Vendor B',75500,'D'),(26,'2026-12-27','SBI','REF1026','Customer X',8800,'C'),(27,'2026-12-28','Axis','REF1027','Customer Y',12500,'C'),(28,'2026-12-01','HDFC','REF1028','Payroll',8800,'D'),(29,'2026-12-02','ICICI','REF1029','Rent',8800,'D'),(30,'2026-12-03','SBI','REF1030','Tax',180000,'D'),(31,'2026-12-04','Axis','REF1031','Customer Z',12500,'C'),(32,'2026-12-05','HDFC','REF1032','Vendor A',75500,'D'),(33,'2026-12-06','ICICI','REF1033','Vendor B',12500,'D'),(34,'2026-12-07','SBI','REF1034','Customer X',64000,'C'),(35,'2026-12-08','Axis','REF1035','Customer Y',48000,'C'),(36,'2026-12-09','HDFC','REF1036','Payroll',99000,'D'),(37,'2026-12-10','ICICI','REF1037','Rent',180000,'D'),(38,'2026-12-11','SBI','REF1038','Tax',48000,'D'),(39,'2026-12-12','Axis','REF1039','Customer Z',64000,'C'),(40,'2026-12-13','HDFC','REF1040','Vendor A',25000,'D');\nINSERT INTO ledger VALUES (1,'2026-12-02','5100','REF1001',125000),(2,'2026-12-03','1100','REF1002',48000),(3,'2026-12-04','1100','REF1003',180000),(4,'2026-12-05','5200','REF1004',12500),(5,'2026-12-06','5200','REF1005',25000),(6,'2026-12-07','5200','REF1006',64000),(8,'2026-12-09','5100','REF1008',125000),(9,'2026-12-10','5100','REF1009',8800),(10,'2026-12-11','1100','REF1010',12500),(11,'2026-12-12','1100','REF1011',64000),(12,'2026-12-13','5200','REF1012',75500),(13,'2026-12-14','5200','REF1013',12500),(14,'2026-12-15','5200','REF1014',25000),(15,'2026-12-16','1100','REF1015',180000),(16,'2026-12-17','5100','REF1016',180000),(17,'2026-12-18','5100','REF1017',25000),(18,'2026-12-19','1100','REF1018',75500),(20,'2026-12-21','5200','REF1020',64000),(21,'2026-12-22','5200','REF1021',180000),(22,'2026-12-23','5200','REF1022',12500),(23,'2026-12-24','1100','REF1023',8800),(24,'2026-12-25','5100','REF1024',25000),(25,'2026-12-26','5100','REF1025',75500),(26,'2026-12-27','1100','REF1026',8300),(27,'2026-12-28','1100','REF1027',12500),(28,'2026-12-01','5200','REF1028',8800),(29,'2026-12-02','5200','REF1029',8800),(30,'2026-12-03','5200','REF1030',180000),(31,'2026-12-04','1100','REF1031',12500),(32,'2026-12-05','5100','REF1032',75500),(34,'2026-12-07','1100','REF1034',64000),(35,'2026-12-08','1100','REF1035',48000),(36,'2026-12-09','5200','REF1036',99000),(37,'2026-12-10','5200','REF1037',180000),(38,'2026-12-11','5200','REF1038',48000),(39,'2026-12-12','1100','REF1039',64000),(40,'2026-12-13','5100','REF1040',25000),(99,'2026-12-30','5200','REF9999',15000);";
window.AURA_COURSES = [["Python for Everybody (free)", "https://www.py4e.com/"], ["SQLBolt interactive SQL", "https://sqlbolt.com/"], ["Google Machine Learning Crash Course", "https://developers.google.com/machine-learning/crash-course"], ["Hugging Face LLM Course", "https://huggingface.co/learn"], ["Andrej Karpathy: Neural Networks, Zero to Hero", "https://karpathy.ai/zero-to-hero.html"]];
