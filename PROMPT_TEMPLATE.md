# Prompt template: turn questions into a test file

Copy everything inside the box below into any AI chat (Claude, ChatGPT, Gemini). Fill the 4 lines under **TEST DETAILS**, paste your questions at the end, and send. The AI replies with one JSON file. Save it as the file name it gives you and add it to the `tests/` folder.

````text
Convert the questions below into ONE JSON file for my UPPCS mock test website.
Reply with only the JSON inside a single ```json code block, then one line:
"File name: <file name>". No other text.

TEST DETAILS
- Title: <e.g. History 03 Vedic Age>
- Kind: <full | sectional | subject | pyq>
- Date: <YYYY-MM-DD>
- Time in minutes: <e.g. 40, or leave blank for 0.8 min per question>

FILE NAME
<date>_<kind>-<short-name>.json, all lowercase, hyphens instead of spaces.
For a subject test: <date>_subject-<subject>-<NN>-<1 to 3 chapter words>.json, where NN is
the next unused number for that subject (01, 02, 03 …). Never give two tests the same
subject and number. The site shows it as "History 3 · Vedic Age".
Examples: 2026-12-20_full-length-01.json, 2026-12-26_subject-history-03-vedic-age.json,
2026-12-21_sectional-history-geography-02.json

TOP-LEVEL FIELDS
{
  "title": "...",
  "kind": "full" | "sectional" | "subject" | "pyq",
  "subject": "<main subject key, or general for full/sectional>",
  "date": "YYYY-MM-DD",
  "durationMinutes": <number>,          // omit if blank above
  "marksPerQuestion": 1.3333,
  "negativeFraction": 0.3333,
  "questions": [ ... ]
}

EVERY QUESTION HAS
- "no": 1, 2, 3 … in order, no gaps, no repeats
- "type": one of "statements", "assertion_reason", "match", "chronology", "mcq"
- "subject": one of "polity", "history", "geography", "environment", "science",
  "economy", "current_affairs", "schemes", "up_special",
  "international_relations", "csat", "general"
- "options": exactly 4 strings for A, B, C, D, WITHOUT the letters "(a)", "A." etc.
  (leave out "options" for assertion_reason; the site adds the standard 4)
- "answer": "A", "B", "C" or "D"
- "explanation": 1–3 sentences on why the answer is right

HINDI (REQUIRED): the question part must be in English AND Hindi; the options stay
English only. For every English text field below, add a Hindi twin with "_hi" at the
end of its name, with the same number of items in the same order:
question_hi, statements_hi, prompt_hi, assertion_hi, reason_hi, listIHeading_hi,
listIIHeading_hi, listI_hi, listII_hi, items_hi, explanation_hi.
Use the standard Hindi of UPPCS papers (e.g. "निम्नलिखित कथनों पर विचार कीजिए:",
"उपर्युक्त कथनों में से कौन-सा/से सही है/हैं?", "अभिकथन (A)", "कारण (R)", "सूची-I", "सूची-II").
Leave out listII_hi when List-II is only numbers or years. Never translate "options".

TYPE-SPECIFIC FIELDS (do not number items yourself; the site numbers them)
1. statements:  "question" (intro line), "statements": [ ... ],
                "prompt": "Which of the statements given above is/are correct?"
2. assertion_reason: "assertion": "...", "reason": "..."
   Answer key: A = both true, R explains A; B = both true, R does not explain A;
               C = A true, R false; D = A false, R true
3. match:       "question" (optional), "listIHeading", "listIIHeading",
                "listI": [4 items, shown as A–D], "listII": [4 items, shown as 1–4],
                options like "A-3, B-4, C-2, D-1"
4. chronology:  "question": "Arrange the following in chronological order:",
                "items": [ ... ], options like "2, 3, 1, 4"
5. mcq:         "question": "..."

RULES
- Keep my questions, options and answers exactly as I give them. Only fix obvious typos.
- If my question has no answer or explanation, work it out, and start that
  explanation with "[Check] ".
- Do not drop any question. If one cannot fit the format, still include it as "mcq".
- If my questions are only in English, translate the question part into Hindi yourself.
  If they are only in Hindi, translate the question part and options into English
  (options in English only).
- Output must be valid JSON: double quotes, no comments, no trailing commas.

EXAMPLE OF ONE QUESTION OF EACH TYPE (Hindi shown on the first two; add it to every question)
[
 {"no":1,"type":"statements","subject":"polity",
  "question":"Consider the following statements regarding the Finance Commission:",
  "question_hi":"वित्त आयोग के संबंध में निम्नलिखित कथनों पर विचार कीजिए:",
  "statements":["It is constituted under Article 280.","Its recommendations are binding on the Union."],
  "statements_hi":["इसका गठन अनुच्छेद 280 के अंतर्गत होता है।","इसकी सिफारिशें केंद्र पर बाध्यकारी हैं।"],
  "prompt":"Which of the statements given above is/are correct?",
  "prompt_hi":"उपर्युक्त कथनों में से कौन-सा/से सही है/हैं?",
  "options":["1 only","2 only","Both 1 and 2","Neither 1 nor 2"],
  "answer":"A","explanation":"Article 280 creates it; its recommendations are advisory.",
  "explanation_hi":"अनुच्छेद 280 इसका प्रावधान करता है; इसकी सिफारिशें सलाहकारी हैं।"},
 {"no":2,"type":"assertion_reason","subject":"environment",
  "assertion":"Lichens are used as indicators of air pollution.",
  "assertion_hi":"लाइकेन का उपयोग वायु प्रदूषण के संकेतक के रूप में किया जाता है।",
  "reason":"Lichens are highly sensitive to sulphur dioxide.",
  "reason_hi":"लाइकेन सल्फर डाइऑक्साइड के प्रति अत्यधिक संवेदनशील होते हैं।",
  "answer":"A","explanation":"Lichens die out in SO2-polluted air, so R explains A.",
  "explanation_hi":"SO2 वाली वायु में लाइकेन नहीं पनपते, इसलिए R, A की सही व्याख्या है।"},
 {"no":3,"type":"match","subject":"history","listIHeading":"Battle","listIIHeading":"Year",
  "listI":["First Battle of Panipat","Battle of Khanwa","Battle of Chausa","Second Battle of Panipat"],
  "listII":["1556","1539","1526","1527"],
  "options":["A-3, B-4, C-2, D-1","A-4, B-3, C-2, D-1","A-3, B-2, C-4, D-1","A-1, B-4, C-2, D-3"],
  "answer":"A","explanation":"1526, 1527, 1539, 1556."},
 {"no":4,"type":"chronology","subject":"history",
  "question":"Arrange the following events in chronological order:",
  "items":["Jallianwala Bagh massacre","Partition of Bengal","Lucknow Pact","Simon Commission"],
  "options":["2, 3, 1, 4","3, 2, 1, 4","2, 1, 3, 4","1, 2, 3, 4"],
  "answer":"A","explanation":"1905, 1916, 1919, 1928."},
 {"no":5,"type":"mcq","subject":"up_special",
  "question":"Dudhwa National Park is located in which district of Uttar Pradesh?",
  "options":["Bahraich","Lakhimpur Kheri","Pilibhit","Shravasti"],
  "answer":"B","explanation":"Dudhwa is in Lakhimpur Kheri."}
]

MY QUESTIONS
<paste your questions here>
````

## After you get the file

Send me the JSON file and tell me it is ready. I will check it against the format (all questions present, 4 options each, valid answers, valid JSON), report any problems, and add it to `tests/`. It appears on the site within a minute or two.
