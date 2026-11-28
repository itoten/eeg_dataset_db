Second review of datasets whose content_class is still undecided.

Follow tools/audit/REVIEWER.md exactly (read it first). Your batch is cache/audit/batches/<BATCH>.json;
write cache/audit/results/<BATCH>.json in the format REVIEWER.md gives.

Each dataset was reviewed once already; the earlier result is in cache/audit/results/*.json (grep for its
dataset_id). It stayed undecided for one of these reasons — fix that reason:
- The verdict had no quote that a script could find verbatim at its URL, or (for "keep") no quote that
  names EEG/iEEG/ECoG/PSG together with the data. Find such a sentence and copy it exactly from the page
  text as fetched (for Zenodo, from cache/zenodo/<id>.json; for OpenNeuro, the snapshot description,
  README or dataset_description; file names such as sub-01_task-x_eeg.edf in a file list are acceptable
  quotes when the URL you cite returns that list).
- The sources did not say what the files hold ("unclear"). Read further: the README, the linked paper
  (full text where open), the file list. If the documents still do not say, answer "unclear" again —
  that is a good answer; never guess.

Rules: a verdict must rest on what a document states about the files' contents, never on inference from scripts, file sizes or non-BIDS file names (processed EEG still counts as EEG signals). Never send requests to zenodo.org; use curl/Python with at least 2 s between requests to the same
host and stop on 403/429. Do not leave background jobs running. Reply with only one line: the result
path and counts of verdicts.
