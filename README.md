# CampusCite

**Your private, offline syllabus assistant.**

Have a giant 157-page college syllabus PDF and don't want to scroll through it for ten minutes just to find one course code, credit count, or list of textbooks? **CampusCite** lets you ask questions in plain English—like a helpful librarian sitting right on your laptop—and replies with the exact PDF page numbers so you can double-check every answer yourself.

Best of all:
- **Private & offline:** Once set up, it runs completely on your own computer. No API keys, no paid accounts, and no internet needed to ask questions.
- **Honest when it doesn't know:** If a question isn't inside the syllabus PDF (like tuition fees or exam dates), it says `"Not found in the provided document."` instead of making something up.
- **Show-your-work receipts:** Every answer comes with expandable snippets straight from the PDF so you can verify it yourself.

---

## How It Works
Demo video link: https://drive.google.com/drive/folders/12X7JbN8nOp1b1AxMFC3cAnP6Y7-bcODJ?usp=sharing

1. **Drop in a syllabus PDF** (`data/aicte_aids.pdf`, the AICTE B.Tech AI & Data Science Model Curriculum).
2. **CampusCite reads and indexes it once** by breaking every page into small, bite-sized notes so it can search them quickly.
3. **Ask a question.** It searches using two methods at the same time—matching exact words/course codes *and* matching meaning (called **hybrid search**)—then pulls the 5 most relevant notes.
4. **A safety check runs first.** If nothing in the PDF looks closely related (and there's no exact course code match), it immediately says it couldn't find the answer.
5. **A small local AI (`phi4-mini`) writes the answer** using *only* those notes, along with the page references.
---
## Three worst faliure i would fix next :
1. **Q1, Q3, Q4:** PDF tables got mangled into flat text. **Fix:** Read those tables properly as clean rows so each subject keeps its semester assignment intact.
2. **Q15:** PC302's book list spilled over onto the next page without its code attached, so the system grabbed another course's Stallings book instead. **Fix:** Carry the course code tag across page breaks.
3. **Q5, Q8, Q17, Q18 (False refusals):** The 0.70 cutoff was too strict and blocked short, misspelled, and jargon-heavy questions with no course code. **Fix:** Let keyword matches and typo matches pass through, then re-tune the cutoff to be more accurate.
---

## What You Need Before Starting

- A laptop or desktop with **at least 8 GB of RAM** and **about 5 GB of free disk space**.
- An internet connection **only for the one-time setup** (to download Python, Ollama, and the two small AI models).
- Works on **Windows**, **Mac**, and **Linux**.

---

## Step-by-Step Setup 

### Step 1: Install Python
Python is the free program that runs the app.
1. Go to [python.org/downloads](https://www.python.org/downloads/) and download **Python 3.12** (or newer).
2. Run the installer.
   - **Important for Windows users:** On the very first screen of the installer, tick the checkbox that says **"Add Python to PATH"** before clicking *Install Now*.
   - **Mac users:** Just follow the normal installer prompts.

### Step 2: Install Ollama & Download the AI Model
Ollama is the free app that runs the AI brain (`phi4-mini:3.8b`) right on your computer.
*(This model isn't stored on GitHub because it's around 2.5 GB, so Ollama downloads it for you once.)*

1. Go to [ollama.com/download](https://ollama.com/download) and install Ollama for your computer.
2. **Open the Ollama app** once after installing so it runs quietly in the background (you'll see a small llama icon in your Mac menu bar or Windows system tray).
3. Open your computer's text window (called a Terminal or Command Prompt):
   - **Mac:** Press `Cmd + Space`, type **Terminal**, and press `Enter`.
   - **Windows:** Press the `Windows` key, type **Command Prompt**, and press `Enter`.
4. Copy and paste this single line, then press `Enter`:
   ```bash
   ollama pull phi4-mini:3.8b
   ```
5. Wait until it finishes downloading (takes a few minutes depending on your Wi-Fi). You only have to do this once.

### Step 3: Download This Project
- **Easiest way (no Git needed):**
  1. Click the green **Code** button at the top of this GitHub page.
  2. Click **Download ZIP**.
  3. Unzip/extract the downloaded folder somewhere easy to find, like your **Desktop** (rename it to `campus-cite` if you like).
- **If you already use Git:**
  ```bash
  git clone https://github.com/saketsahu1061/campus-cite
  cd campus-cite
  ```

### Step 4: Open Your Terminal Inside the Project Folder
- **Windows:** Open the `campus-cite` folder, click the address bar at the top, type `cmd`, and press `Enter`.
- **Mac:** Right-click the `campus-cite` folder in Finder and pick **New Terminal at Folder** (or open Terminal, type `cd ` with a space after it, drag the folder into the Terminal window, and press `Enter`).

### Step 5: Install the Helper Packages (One-Time)
Copy and paste the line for your computer and press `Enter`:

- **Mac / Linux:**
  ```bash
  python3 -m pip install -r requirements.txt
  ```
- **Windows:**
  ```bash
  python -m pip install -r requirements.txt
  ```
*(Wait until the text stops scrolling—it may take 1 to 3 minutes.)*

### Step 6: Start CampusCite!
Make sure the **Ollama app is still open in the background**, then run:

- **Mac / Linux:**
  ```bash
  python3 -m streamlit run app.py
  ```
- **Windows:**
  ```bash
  python -m streamlit run app.py
  ```

**What happens on the very first launch:**
- Your browser will automatically open `http://localhost:8501`.
- The app automatically downloads the tiny search helper model (`BAAI/bge-small-en-v1.5`, around 130 MB — not stored on GitHub) and builds a searchable index of the PDF. That first load takes roughly 1–2 minutes.
- **Every time after that:** Just open Ollama, run Step 6, and it opens in seconds—even with Wi-Fi turned off.

To **stop the app**, click back inside the Terminal window and press `Ctrl + C`.

---

## Try Asking These First

- `What are the objectives of BS102?`
- `How many credits does PC203 have assigned?`
- `What topics are covered in Module V of HS301?`
- `What is the course code for Applied AI?`
- `What is the semester tuition fee for the B.Tech in AI and Data Science program?` *(tests that it honestly refuses when something isn't in the PDF)*

Inside the app, you can also switch between **hybrid** (recommended) and **dense** (older baseline) in the left sidebar, and click **View source passages** under any answer to read the exact PDF text it pulled from.

---

## If Something Goes Wrong

| What you see | How to fix it |
| :--- | :--- |
| **"Ollama isn't running"** | Open the Ollama app from your Start menu / Applications folder, wait a few seconds, and click **Ask** again. |
| **"Model 'phi4-mini:3.8b' not found"** | Run `ollama pull phi4-mini:3.8b` in Terminal and wait for it to finish. |
| **`'python3' is not recognized`** (Windows) | Use `python` instead of `python3` in Steps 5 and 6. |
| **`'python' is not recognized`** (Windows) | Re-run the Python installer and make sure **"Add Python to PATH"** is checked. |
| **Blank page in the browser** | Wait 10–15 seconds for the models to load on first launch, then refresh the page. |
| **Slow replies** | First answer takes a bit longer while the model wakes up; after that, answers usually take ~2–6 seconds on a modern laptop CPU. |

---

## What's Inside This Folder

- `app.py` — The web app you interact with in your browser.
- `eval.py` — Script that tests the system against 25 quiz questions and saves the results.
- `src/` — The behind-the-scenes logic (PDF reading, hybrid search, AI prompting, and logging).
- `data/aicte_aids.pdf` — The 157-page AICTE B.Tech AI & DS Model Curriculum PDF.
- `data/calibration_qs.json` — 6 practice questions used to pick the safety-check cutoff (`0.70`).
- `data/eval_qs.json` — 25 test questions (10 easy, 10 hard, 5 unanswerable).
- `outputs/` — Saved evaluation spreadsheets, charts, and `query_log.csv` (which keeps a log of every question asked in the app).

---

## Quick Test Results (25-Question Evaluation)

We ran a fair comparison changing **only** the search method (old meaning-only `dense` vs. new `hybrid` with exact course-code boost), keeping everything else identical (`phi4-mini:3.8b`, `bge-small-en-v1.5`, top `5` passages, safety cutoff `0.70`).

| Check | Old (`dense`) | New (`hybrid`) |
| :--- | :---: | :---: |
| Fully correct answers (out of 25) | 11 (44%) | **14 (56%)** |
| Weighted score (counting partial answers as 0.5) | 11.5 (46%) | **15.0 (60%)** |
| Correctly refused unanswerable questions (Q21–25) | 5 / 5 | **5 / 5** |
| Unnecessarily refused answerable questions (Q1–20) | 8 / 20 | **4 / 20** |
| Abstention accuracy (answer vs. refuse) | 68% | **84%** |
| Average reply time | 2.95s | 3.81s |
| Peak memory used (Python + Ollama) | 3.57 GB | **3.27 GB** |


For visual analysis of model report refer to png files in output folder.

---

## Optional: Re-running the 25-Question Test Yourself

If you want to reproduce the CSV results (takes a few minutes with Ollama running):
- **Mac / Linux:** `python3 eval.py`
- **Windows:** `python eval.py`

This generates `outputs/eval_dense.csv` and `outputs/eval_hybrid.csv`.
