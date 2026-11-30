Collect how long each participant was recorded.

Follow tools/audit/REVIEWER.md exactly (read it first). Your batch is cache/audit/batches/<BATCH>.json;
write cache/audit/results/<BATCH>.json in the format REVIEWER.md gives. Leave every other part of the
format alone: this pass is only about these facts, and the verdict and relations may stay as unchanged/none.

For each dataset, find in the documents (README, dataset_description, the paper, the repository record) a
statement of:
- hours_per_subject_reported: how long a typical or every participant was recorded, in all sessions together
  ("each participant was recorded for 2 hours", "15-minute resting recording per subject", "mean recording
  length 7.9 h"). Give `value` as the number written in the quote and `unit` (second, minute, hour, day).
  A per-session length is NOT enough unless the document also gives the number of sessions in a sentence
  you quote; then report nothing here and say so in notes.
- days_per_subject_reported: over how many days each participant was recorded ("recorded over 5 days",
  "two weeks of continuous recording"); `value` as written, `unit` day or week.
- hours_reported: total hours of the whole dataset, if the documents state it (scope: whole dataset).
- n_subjects_reported: only if it is still missing in the batch item and a document states it (whole dataset).

Always give the `paper` object for every dataset whose record or README names a paper (doi, title, url, and
`read`: full_text, abstract_only or not_open), as REVIEWER.md shows.
When you have read the paper's full text (`"paper": {..., "read": "full_text"}`) and the record and found no
statement for a field, list it in `"not_stated": ["hours_reported", "hours_per_subject_reported",
"days_per_subject_reported"]` (only those you looked for and did not find). Do not list a field when you could
read only the abstract or the paper would not open: then just give nothing for it.

Rules: a fact rests on a sentence that states it; never compute one from a file size, a sampling rate, file
counts, or the number of trials; never divide a total by a number of subjects. If the documents do not state
it, give no fact for that field (silence is a good answer). Never send requests to zenodo.org (read
cache/zenodo/<id>.json) or kaggle.com (read cache/kaggle/view/ copies); other sites: at least 2 s between
requests to the same host, stop on 403/429. Do not download data files. Keep temporary files under 50 MB
and delete them. Do not leave background jobs running. Reply with only one line: the result path and counts
of facts per field.
