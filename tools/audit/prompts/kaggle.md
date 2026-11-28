Review of provisionally registered Kaggle datasets.

Follow tools/audit/REVIEWER.md exactly (read it first). Your batch is cache/audit/batches/<BATCH>.json;
write cache/audit/results/<BATCH>.json in the format REVIEWER.md gives.

For each dataset, read the saved Kaggle view API copy cache/kaggle/view/<owner>__<slug>.json (title,
subtitle, description, license) and cite the dataset URL https://www.kaggle.com/datasets/<owner>/<slug>.
Never send requests to kaggle.com or zenodo.org. Other sites (a paper or original dataset page the
description names): curl/Python, at least 2 s between requests to the same host, stop on 403/429.

What matters most here:
- verdict: does the description state that the files hold EEG/iEEG/ECoG/PSG signals (raw or processed)?
  Quote the sentence. If the description is empty or does not say, answer "unclear" — a good answer.
- If the description says the data come from another dataset (names it, links it, "this is the X
  dataset", "source: ..."), give copy_of with that quote (verdict duplicate_record when it is a re-upload
  of a whole dataset, part_of_larger when it is a part).
- A verdict must rest on what the description states, never on the title alone when the title is generic,
  and never on file names, column names, sizes, or general knowledge of a famous dataset.
- Processed EEG (band powers over time, spectrograms, CWT images, epochs) still counts as EEG signals;
  only features with no time course, statistics, code or documents are "no EEG".

Disk space is very low: do not download files; keep temporary files under 50 MB and delete them. Do not leave background jobs running. Reply with only one line: the result path and counts of verdicts.
