***[26 KMove]***

## Streamlit 1) pages, text, markdown
## Streamlit 2) dataframe, table（一部）

**2026年12月1日（111日目）の振り返り**

---

### ① マルチページアプリの構成

#### ● app.py

Streamlitアプリの開始ファイル（エントリーポイント）。

#### ● pagesフォルダ

複数のページを管理するためのフォルダ。
各Pythonファイルがサイドバーのメニューに自動的に追加される。

#### ● フォルダ構成

<pre>
streamlit/
├── app.py
└── pages/
    ├── 01_text_elements.py
    ├── 02_text_markdown.py
    ├── 03_text_code_latex.py
    └── 04_dataframe.py
</pre>

#### ● アプリの実行

streamlitフォルダ内で以下のコマンドを実行する。

`python -m streamlit run app.py`

---

### ② テキストの表示

| 関数 | 機能 |
|:---|:---|
| `st.title()` | メインタイトル |
| `st.header()` | セクションの見出し |
| `st.subheader()` | 小見出し |
| `st.text()` | 通常の文字列 |
| `st.caption()` | 補足説明 |
| `st.write()` | データ型に応じた表示 |

#### ● text()とwrite()の違い

- `text()`：通常の文字列を表示する。
- `write()`：データ型に応じて表示形式が変わる。

DataFrameや辞書などを表示する場合は、
`write()`を使用すると便利である。

#### ● ページの移動

- `st.button()`：クリックした実行時にTrueを返す。
- `st.switch_page()`：指定したページに移動する。

ファイルのパスはapp.pyの位置を基準に指定する。

---

### ③ Markdownによる文章の装飾

Markdownとは、簡単な記号を使って文章を装飾する記法である。

| 記法 | 機能 |
|:---|:---|
| `#` ～ `######` | 見出し |
| `**文字**` | 太字 |
| `*文字*` | 斜体 |
| `~~文字~~` | 取り消し線 |
| バッククォート | インラインコード |
| `-` | 順序なしリスト |
| `1.` | 順序付きリスト |
| `>` | 引用 |
| `---` | 区切り線 |
| `[表示名](URL)` | リンク |

#### ● 表の配置

| 記法 | 配置 |
|:---|:---|
| `:---` | 左揃え |
| `:---:` | 中央揃え |
| `---:` | 右揃え |

#### ● Streamlit独自の記法

- `:blue[文字]`：文字色の指定
- `:bar_chart:`：絵文字の表示

見出し、番号、記号、区切り線を組み合わせることで、
分析レポートの視認性と可読性を高めることができる。

---

### ④ ソースコードと数式の表示

#### ● st.code()

ソースコードをコードブロックとして表示する。

`language`で言語を指定することで、構文を強調できる。

#### ● st.latex()

LaTeX形式で数学や統計の数式を表示する。

| 記法 | 意味 |
|:---|:---|
| `\frac{a}{b}` | 分数 |
| `\sqrt{x}` | 平方根 |
| `\sum` | 総和 |
| `\bar{x}` | 平均値などを表す上線 |
| `\sigma` | 母標準偏差の記号 |
| `^` | 上付き文字 |
| `_` | 下付き文字 |

#### ● Raw String

文字列の前に`r`を付けることで、
バックスラッシュをそのまま扱うことができる。

※ `code()`と`latex()`は表示用の関数であり、
コードの実行や数式の計算は行わない。

---

### ⑤ DataFrameと静的テーブル

#### ● st.dataframe()

並べ替えやスクロールが可能な表を表示する。

| パラメータ | 機能 |
|:---|:---|
| `width='stretch'` | 表示領域の幅に合わせる |
| `width=500` | 幅を500pxに指定する |
| `hide_index=True` | インデックスを非表示にする |
| `column_config` | 列の表示形式を設定する |
| `NumberColumn()` | 数値型の列を設定する |
| `format` | 数値の表示形式を指定する |

#### ● dataframe()とtable()の違い

| 比較項目 | dataframe() | table() |
|:---|:---:|:---:|
| 表示形式 | 動的 | 静的 |
| 並べ替え | ○ | × |
| データ探索 | ○ | △ |
| 主な用途 | データ分析 | 結果の要約 |

column_configを使用すると、元のデータを変更せずに
列名や数値の表示形式を変更できる。

---

### ⑥ 応用実習

授業で学んだ機能を使い、
商品別の売上分析レポートを作成する。

| 商品名 | 売上（万円） |
|:---|---:|
| ノートPC | 1,500 |
| モニター | 1,200 |
| キーボード | 800 |
| **合計** | **3,500** |

※ 学習用のサンプルデータ

#### ● 実習内容

- テキストによる分析概要の表示
- Markdownによる分析レポートの作成
- SQL文と統計数式の表示
- DataFrameによる売上データの表示
- 静的テーブルによる分析結果の要約

---

### ⑦ 実習コード

- [app.py](../streamlit/app.py)
- [01_text_elements.py](../streamlit/pages/01_text_elements.py)
- [02_text_markdown.py](../streamlit/pages/02_text_markdown.py)
- [03_text_code_latex.py](../streamlit/pages/03_text_code_latex.py)
- [04_dataframe.py](../streamlit/pages/04_dataframe.py)

---

### 参考資料

- [Streamlit公式サイト](https://streamlit.io)
- [Streamlit公式ドキュメント](https://docs.streamlit.io)

---

### ⚙️ 開発環境とデプロイ

#### ● 開発環境

- Python 3.11
- VS Code
- Streamlit
- Pandas

#### ● ライブラリのインストール

`python -m pip install streamlit pandas`

#### ● デプロイ

GitHubとStreamlit Community Cloudを連携し、
Webアプリを公開できる。

requirements.txtには実行に必要なライブラリを記述する。
GitHubにコードをpushすると、公開アプリにも変更が反映される。