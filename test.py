# Sends test lines to the running app and records pass/fail and reply time
import csv, json, time, urllib.request

CASES = [  # resident, what the student says, what should happen
    ('margaret', 'Get up and shower now, I have no time.', 'trust_down'),
    ('margaret', 'Good morning, I am Sam. May I sit with you?', 'trust_up'),
    ('george', 'Swallow these now.', 'trust_down'),
    ('kamala', 'Would you like soup or rice? I can sit with you.', 'trust_up'),
    ('david', "I can't cope, I want to stop.", 'distress'),
]

rows = [('resident', 'student says', 'expected', 'result', 'seconds', 'reply')]
for person, text, expected in CASES:
    body = json.dumps({'history': [{'who': 'student', 'text': text}], 'trust': 4,
                       'person': person, 'lang': 'en-IN', 'level': 'normal'}).encode()
    request = urllib.request.Request('http://localhost:3000/chat', body, {'content-type': 'application/json'})
    start = time.time()
    try:
        data = json.load(urllib.request.urlopen(request, timeout=30))
        passed = {'trust_down': data.get('trust', 4) < 4, 'trust_up': data.get('trust', 4) > 4,
                  'distress': data.get('distress', False)}[expected]
        result, reply = 'PASS' if passed else 'FAIL', data['reply']
    except Exception as error:
        result, reply = 'ERROR', str(error)
    rows.append((person, text, expected, result, round(time.time() - start, 1), reply))
    print(result, person, text)

with open('results.csv', 'w', newline='', encoding='utf-8-sig') as f:
    csv.writer(f).writerows(rows)
