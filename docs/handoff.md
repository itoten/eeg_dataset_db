# 引き継ぎ: 別の PC で作業を再開する

状態: 2026-11-28 時点。作業を再開したら、この文書の「今の位置」を書き換える。

## 1. 再開の手順

1. リポジトリをクローンし、commit 前の検証を有効にする。

   ```bash
   git clone https://github.com/itoten/eeg_dataset_db.git
   cd eeg_dataset_db
   git config core.hooksPath tools/hooks
   python3 tools/validate.py   # 0 error(s) で終わること
   ```

2. git に入っていないもの(`local/` と `cache/` の一部)を、移行用の圧縮ファイルからリポジトリの直下に展開する。
   `local/` が無くても DB は使えるが、共有ページの組み立て(`tools/site/build.py`)は
   `local/paper_usage/three_fm_papers.tsv` を読む。`cache/` が無くても全部取り直せるが、
   配布サイトに同じ問い合わせをもう一度送ることになる(下の 3 節)。

   ```bash
   tar xzf eeg_handoff_YYYY-MM-DD.tar.gz   # リポジトリの直下で
   ```

   圧縮ファイルには、旧 PC の Claude の記憶(`handoff_extra/memory/`)と、親フォルダの
   `CLAUDE.md` の写し(`handoff_extra/projects_CLAUDE.md`)も入っている。新しい PC の
   Claude の記憶の場所へ写すかどうかは maintainer が決める(Claude の記憶は作業フォルダの
   パスごとに分かれる)。

3. 環境変数を設定する(値はリポジトリに書かない)。

   | 変数 | 使う道具 | 中身 |
   |---|---|---|
   | `ZENODO_CONTACT` | `tools/harvest/zenodo_client.py` | User-Agent に添える連絡先 |
   | `POLITE_CONTACT` | `tools/harvest/polite.py`(Zenodo 以外の API) | 同上 |
   | `KAGGLE_API_TOKEN` | `tools/harvest/kaggle_view.py` | Kaggle の API トークン。代わりにホームの `.kaggle/access_token` に置いてもよい |
   | `ZENODO_TOKEN` | `zenodo_client.py`(任意) | 無くても動く |

   トークンは圧縮ファイルに入れていない。maintainer が自分で写すか、新しく作る。

4. 共有ページ: https://claude.ai/artifact/E1aT4miDuEZVVG7j6ns57V(v39)。`data/` を変えたら
   `python3 tools/site/build.py` で `cache/site/index.html` を作り直し、この URL に publish する
   (別の会話からは URL を `url` に渡す。渡さないと別のページができてしまう)。
   保存した絞り込みは、ページではなくその artifact の db(`presets`)にあるので、作り直しても消えない。
   publish で `capabilities` を省けば db の宣言は引き継がれる。`{}` を渡すと消えるので渡さない。
   サインインしていない閲覧者には db が渡らないので、ページに埋め込んだ写し
   (`tools/site/presets.json`、読み込みだけ)を見せる。db の条件を変えたらこの写しも合わせて作り直す。

## 2. 今の位置(2026-11-28)

- 登録は 3,376 件。資料調査の進み具合は `docs/plans/0002-documents-check-survey.md` の §5、
  選定基準の絞り込みは `docs/plans/0003-selection-criteria-filters.md`。
- Zenodo: 検索による収集と、月次ダンプ(2026-11-15 版、約 890 万件)の全件照合が済んだ。
  ダンプだけに載っていた EEG のデータセットを 4 件登録した(commit 8f1c35f)。
  ダンプ本体(14 GB)は移行しない。要るときは `tools/harvest/zenodo_dump.py` で取り直す
  (毎秒 360 KB ほどで約 11 時間)。
- Kaggle: 751 件のうち 508 件のメタデータを保存した。残りは 243 件。Kaggle は
  トークンを付けても約 400 件で 403 を返し、1 時間後もまだ拒否していたので、止めてある。
  `polite.py` で、1 日 150 件までにし、403 が出たら 24 時間止まるようにした。
  **再開は maintainer の指示があってから**。
- 未判定(`content_class` が空): Kaggle が 751 件中 646 件、その他が 146 件。
  照合担当が「資料からはファイルの中身が分からない」としたもの。

## 3. maintainer の判断待ち

1. **Q1 の意味**: SCImago の 2025 年版を取り込んだ(2026-11-30、175 誌中 164 誌、Q1 は 124 誌)。
   専門家の言う Q1 が SJR(SCImago)か JCR(Clarivate、有料)かは未確認。新しい年の CSV は
   ブラウザで落として `cache/journals/scimagojr_<年>.csv` に置き、`python3 tools/harvest/sjr_import.py` に渡す。
2. (2026-11-30 に決定)1 人あたりの時間は合計時間÷被験者数で見る。「5日以上」は「収録が 5 日以上に
   わたる」と暫定で読む。どちらも `docs/plans/0003-selection-criteria-filters.md` の §3。
3. **Kaggle の再開**(残り 243 件)。
4. **範囲の線引き**: 脊髄の記録、DBS の単一ニューロン、Neuropixels、動物の EEG を探すかどうか
   (`cache/audit/state.json` の `for_maintainer`)。
5. **ブラウザでの確認**: DEAP と EPFL P300 の配布ページは、こちらからは開けなかった。

## 4. 作業ごとの再開の仕方

- **照合(審査)のバッチ**: 指示書は `tools/audit/prompts/`、待ち行列は `tools/audit/enqueue.sh`。
  失敗したバッチは `data/` と `views/` を git で戻すので、流す前に commit しておく。
- **選定基準の収集**: 雑誌の情報は `journals_fetch.py` → `journals_sources.py` → `journals_build.py`
  (OpenAlex、キー不要)。SJR は上の 3 節の 1。
- **Zenodo の新しいレコード**: `zenodo_dump.py` → `python3 -I tools/harvest/zenodo_dump_scan.py`
  → `zenodo_register.py cache/candidates/zenodo_dump.json`。
- **Kaggle**: `python3 tools/harvest/kaggle_view.py`(保存済みは飛ばす)。

## 5. 守ること(旧 PC の Claude の記憶と親フォルダの決まりから)

- maintainer の個人名・メールアドレス・ローカルのパスを、ファイルにも commit にも書かない。
- `git add` はパスを明示する。force push・reset --hard などは事前に確認する。
- データファイルは落とさない(DB は数えない・測らない)。アカウントやトークンを代わりに作らない。
- DB の設計の変更は maintainer の指示があるときだけ。「使える/使えない」の判断は書かない。
- token は節約する: 照合は並列 3 程度で、機械的な照合は Sonnet に任せる。報告は短く、日本語で。
- 配布サイトに迷惑をかけない(SKILL.md の「Repository sites」)。
