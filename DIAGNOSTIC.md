# Day 1 – FDE Diagnostic Tasks

**Total time: 60 minutes**

## Rules

- No AI tools.
- No help from classmates.
- Official documentation is allowed:
  - https://nextjs.org/docs
  - https://react.dev
  - https://docs.python.org
  - https://developer.mozilla.org
- If you are stuck for 5 minutes, ask your mentor for a hint.
- Hints are normal and will be noted.
- You may skip a task and return to it later.
- Move to the next task when your mentor calls time.
- Run all commands in the VS Code terminal, inside this project folder (the folder containing `package.json`).
- Write all answers in `ANSWERS.md`.

---

## Task 0 – Start the project

**Time: 3 minutes**

1. Open the VS Code terminal.
2. Run:

```bash
npm run dev
```

3. Open the local URL printed in the terminal after `Local:`.

**Done when:** The page showing **Support desk: diagnostic** opens in your browser.

Write the URL you opened in `ANSWERS.md`.

If you are online, type `STARTED` in the class chat when the page opens.

---

## Task 1 – Build a page

**Time: About 13 minutes**

Create a new page at:

`/requests`

Requirements:

1. Display every request from `data/requests.js`.
2. Show each request's title and status.
3. Make each request title a link to `/requests/<id>` for that request.
4. Add a link on the home page that navigates to `/requests`.

**Important:** Do not modify `data/requests.js`.

**Done when:** The `/requests` page displays all requests and the links work.

---

## Task 2 – Fix a bug

**Time: About 12 minutes**

Open:

`/requests/2`

It should display the request titled **Charged twice**, but the page currently crashes.

Your task:

1. Find the cause of the error.
2. Fix it using the smallest change you can.
3. Verify that all three URLs work:

- `/requests/1`
- `/requests/2`
- `/requests/3`

**Important:** Do not modify `data/requests.js`.

**Optional – Only if you finish early:** Make `/requests/99` display `Request not found` instead of crashing.

You will explain the bug and your fix in Task 5.

---

## Task 3 – Python

**Time: 12 minutes**

Open:

`python/triage.py`

### A. Predict

Before running the program, write exactly what you think it will print in `ANSWERS.md`.

### B. Run

From the project folder, run:

```bash
python python/triage.py
```

On macOS/Linux, you can use:

```bash
python3 python/triage.py
```

On Windows, you can also use:

```bash
py python/triage.py
```

Write the actual output in `ANSWERS.md`.

If it differs from your prediction, explain why in one sentence.

### C. Modify

In `python/triage.py`, add a function named:

`high_priority_titles(items)`

It must return a list containing the titles of all high-priority requests.

Print the function's result for the existing `requests` data.

---

## Task 4 – HTTP and SQL

**Time: 12 minutes**

Answer all Task 4 questions in `ANSWERS.md`.

If you do not know an answer, write **"don't know"** rather than guessing.

### Q1. HTTP status codes

Write the HTTP status code for each situation:

a. A new request was saved successfully.

b. The list of requests was returned.

c. A form was sent without a title.

d. The user is not logged in.

e. A logged-in customer tries an action only support agents may do.

f. Request 999 does not exist.

g. The server code crashed.

### Q2. HTTP methods

Which HTTP method would you use to:

a. Get the list of requests?

b. Create a request?

c. Change only the status of a request?

d. Delete a request?

### Q3. SQL query order

Put these SQL lines in the correct order to get the `id`, `title`, and `status` of open, high-priority requests, newest first.

One line is not needed.

```sql
ORDER BY created_at DESC;
WHERE priority = 'high'
SELECT id, title, status
AND status = 'open'
FROM requests
GROUP BY title
```

Write your final order in `ANSWERS.md`.

---

## Task 5 – Explain

**Time: 8 minutes**

Answer the following questions in `ANSWERS.md`.

### Q1. Explain the bug

Explain the bug in `app/requests/[id]/page.js` in four parts:

- Symptom: What happened?
- Cause: Why did it happen?
- Fix: What did you change?
- Verification: How did you check that the fix worked?

### Q2. React key

In your `/requests` page, why does each list item need a React `key`?

### Q3. Your learning needs

Which task was the hardest for you?

What would you need to learn or practise to complete that task independently?

---

## Final step – Commit and push

When your mentor calls time, run:

```bash
git add .
git commit -m "Diagnostic"
git push
```

If `git push` fails, your local commit is enough for now. Tell your mentor so the sign-in issue can be fixed after the activity.

**Remember:** This is a diagnostic activity, not an exam. Be honest about what you know and what you find difficult.