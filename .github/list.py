# Writes quizzes/index.json: every quiz file in the quizzes/ folder, newest commit first.
import json, os, subprocess
ext = ('.docx', '.xlsx', '.xls', '.csv', '.txt')
def when(f):
    out = subprocess.run(['git', 'log', '-1', '--format=%ct', '--', 'quizzes/' + f], capture_output=True, text=True).stdout.strip()
    return int(out or 0)
files = [f for f in os.listdir('quizzes') if f.lower().endswith(ext) and not f.startswith(('.', '~$'))]
files.sort(key=lambda f: (-when(f), f))
items = [{'file': f, 'title': os.path.splitext(f)[0].replace('_', ' ').strip()} for f in files]
json.dump(items, open('quizzes/index.json', 'w'), ensure_ascii=False, indent=1)
print(items)
