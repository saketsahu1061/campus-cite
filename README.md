CampusCite

Your private, offline syllabus assistant.

Got a massive 157-page college syllabus PDF? Scrolling through it for ten minutes just to track down one course code, credit count, or textbook list is tedious. CampusCite solves that. It's like having a helpful librarian sitting right on your laptop. Ask questions in plain English and get back the exact PDF page numbers so you can verify everything yourself.

Here's what makes it great:

- Private and offline. Once you've set it up, it runs entirely on your computer. You won't need API keys, paid subscriptions, or even the internet to ask questions.
- Honest when it doesn't know. When something isn't in the syllabus PDF, like tuition costs or exam schedules, it tells you. It says "Not found in the provided document." instead of making things up.
- Show-your-work receipts. Each answer includes expandable snippets pulled straight from the PDF. You can verify it yourself.

How It Works

Here's the basic flow. First, you drop in a syllabus PDF, like `data/aicte_aids.pdf`, which contains the AICTE B.Tech AI and Data Science Model Curriculum. CampusCite reads and indexes it one time. It breaks every page into small, easy-to-search notes. Then you ask a question. It searches using two methods at once. That means matching exact words and course codes plus matching the overall meaning, which is called hybrid search. It pulls the five most relevant notes. A safety check runs before anything else. If nothing in the PDF looks closely related and there's no exact course code match, it tells you right away it couldn't find the answer. Finally, a small local AI called phi4-mini writes the answer. It uses only those notes and includes the page references.

What You Need Before Starting

Make sure your laptop or desktop has at least eight gigabytes of RAM and about five gigabytes of free disk space. You'll need an internet connection, but only for the initial setup. You'll download Python, Ollama, and two small AI models during that time. After that, everything runs offline. The app works on Windows, Mac, and Linux.

Step-by-Step Setup

Step 1: Install Python

Python is the free program that powers the app.

1. Go to python.org/downloads and download Python 3.12 or anything newer.
2. Run the installer. This is crucial for Windows users: on the first screen of the installer, check the box that says "Add Python to PATH" before clicking Install Now. Mac users should just follow the standard installer prompts.

Step 2: Install Ollama and Download the AI Model

Ollama is the free application that runs the AI brain, phi4-mini:3.8b, directly on your computer. The model isn't on GitHub because it's roughly two and a half gigabytes, so Ollama downloads it for you one time.

1. Go to ollama.com/download and install Ollama for your operating system.
2. After installing, open the Ollama app once so it runs quietly in the background. You'll notice a small llama icon in your Mac menu bar or Windows system tray.
3. Open your computer's text window, which is called a Terminal on Mac or Command Prompt on Windows. Mac users should press Cmd and Space, type Terminal, and press Enter. Windows users should press the Windows key, type Command Prompt, and press Enter.
4. Copy this single line and paste it in, then press Enter:

ollama pull phi4-mini:3.8b

5. Wait while it downloads. This takes a few minutes depending on your Wi-Fi speed. You only need to do this once.

Step 3: Download This Project

The easiest approach requires no Git knowledge.

1. Click the green Code button near the top of this GitHub page.
2. Click Download ZIP.
3. Unzip or extract the folder somewhere convenient, perhaps your Desktop. Feel free to rename it to campus-cite if you prefer.

Alternatively, if you're already familiar with Git:

git clone <your-repo-url>
cd campus-cite

Step 4: Open Your Terminal Inside the Project Folder

Windows users should open the campus-cite folder, click the address bar at the top, type cmd, and press Enter. Mac users can right-click the campus-cite folder in Finder and select New Terminal at Folder. Another option for Mac is opening Terminal, typing cd with a space, dragging the folder into the Terminal window, and pressing Enter.

Step 5: Install the Helper Packages (One-Time)

Copy the line matching your computer type and paste it, then press Enter:

For Mac and Linux:

python3 -m pip install -r requirements.txt

For Windows:

python -m pip install -r requirements.txt

Wait until the text stops scrolling. The process usually takes one to three minutes.

Step 6: Start CampusCite

Make sure Ollama is still open in the background. Then run the right command for your system:

For Mac and Linux:

python3 -m streamlit run app.py

For Windows:

python -m streamlit run app.py

Here's what happens on your very first launch. Your browser automatically opens http://localhost:8501. The app downloads the small search helper model, which is BAAI/bge-small-en-v1.5 at around one hundred thirty megabytes. It's not on GitHub. The app then builds a searchable index of the PDF. That initial load usually takes about one to two minutes. Every time after that, just open Ollama, run Step 6, and it opens in seconds. Wi-Fi isn't even required. To stop the app, go back to the Terminal window and press Ctrl and C.

Try Asking These First

What are the objectives of BS102? How many credits does PC203 have? What topics are covered in Module V of HS301? What is the course code for Applied AI? Finally, ask what the semester tuition fee is for the B.Tech in AI and Data Science program. That last one tests whether the system honestly refuses to answer when information isn't in the PDF.

Inside the app, you're able to switch between hybrid, which is recommended, and dense, which is an older baseline approach. You can find this in the left sidebar. Click View source passages underneath any answer to read the actual PDF text it retrieved.

If Something Goes Wrong

When you see "Ollama isn't running," just open the Ollama app from your Start menu or Applications folder, wait several seconds, and click Ask again. If you get "Model 'phi4-mini:3.8b' not found," run ollama pull phi4-mini:3.8b in Terminal and wait for it to complete. Windows users who encounter "'python3' is not recognized" should use python instead of python3 in Steps 5 and 6. For "'python' is not recognized" on Windows, reinstall Python and make sure "Add Python to PATH" is selected. A blank page in the browser usually means you should wait ten to fifteen seconds for models to load on first launch, then refresh. Slow replies are typical. The first answer takes longer while the model starts up. After that, replies typically arrive in two to six seconds on modern laptop processors.

What's Inside This Folder

The app.py file is the web app you interact with in your browser. eval.py is a script that tests the system against twenty five quiz questions and saves results. The src folder contains behind-the-scenes logic covering PDF reading, hybrid search, AI prompting, and logging. You'll find data/aicte_aids.pdf, the full one hundred fifty seven page AICTE B.Tech AI and DS Model Curriculum PDF. There's also data/calibration_qs.json, which holds six practice questions used to determine the safety check cutoff at 0.70. The file data/eval_qs.json contains twenty five test questions split into ten easy, ten hard, and five unanswerable. Finally, the outputs folder stores saved evaluation spreadsheets, charts, and query_log.csv, which records every question asked in the app.

Quick Test Results (25-Question Evaluation)

We conducted a fair comparison by changing only the search method. The old approach used meaning-only dense search while the new one uses hybrid with exact course code boost. Everything else stayed the same: phi4-mini:3.8b, bge-small-en-v1.5, top five passages, and safety cutoff 0.70.

Fully correct answers out of twenty five scored eleven for the old dense method and fourteen for the new hybrid approach. The weighted score, counting partial answers as 0.5, was 11.5 for dense and 15.0 for hybrid. Both methods correctly refused all five unanswerable questions from Q21 through Q25. For answerable questions in Q1 through Q20, dense unnecessarily refused eight answers while hybrid refused only four. The abstention accuracy, measuring answer versus refuse decisions, was 68 percent for dense and 84 percent for hybrid. Average reply time was 2.95 seconds for dense and 3.81 seconds for hybrid. Peak memory usage combining Python and Ollama was 3.57 gigabytes for dense and 3.27 gigabytes for hybrid.

For complete grading details, failure examples, and planned improvements, check PART_B_REPORT.md.

Optional: Re-running the 25-Question Test Yourself

Want to reproduce the CSV results yourself? It takes a few minutes with Ollama running. Mac and Linux users should run python3 eval.py. Windows users should run python eval.py. This creates outputs/eval_dense.csv and outputs/eval_hybrid.csv.
