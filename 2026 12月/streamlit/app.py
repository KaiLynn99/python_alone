import streamlit as st

# ==========================================
# メインページ
# ==========================================

# app.pyはStreamlitアプリのエントリーポイントである。
# pagesフォルダ内のPythonファイルは自動的に認識され、
# サイドバーにページ移動用のメニューが生成される。

st.title('app.py')

content = '''
app.py：Streamlitアプリのエントリーポイント

streamlit run app.py：アプリの実行

pagesフォルダ：各ページの管理

Streamlit Community Cloud：アプリのデプロイ
'''

st.text(content)


# ==========================================
# 主な表示系API
# ==========================================

st.title('APIの概要')

st.markdown('''
| 関数 | 機能 | 用途 |
|---|---|---|
| `st.title()` | タイトル | ページ全体のタイトル |
| `st.header()` | 見出し | 内容の区分 |
| `st.subheader()` | 小見出し | 詳細項目の区分 |
| `st.caption()` | 小さな文字 | 補足説明 |
| `st.text()` | プレーンテキスト | 文字列の表示 |
| `st.write()` | 汎用的な表示 | 様々なデータ型の表示 |
| `st.markdown()` | Markdown | 文章の構成・装飾 |
| `st.code()` | コードブロック | ソースコードの表示 |
| `st.latex()` | 数式 | 数学・統計の数式表示 |
| `st.divider()` | 区切り線 | コンテンツの区分 |
| `st.dataframe()` | インタラクティブな表 | データの探索 |
| `st.table()` | 静的な表 | データの要約 |
| `st.metric()` | 主要指標 | KPIの表示 |
| `st.columns()` | 列分割 | 画面のレイアウト |
''')


# ==========================================
# 入力ウィジェット
# ==========================================

# ユーザーから文字列や数値などの入力を受け取る機能

st.subheader('Input Widgetsの概要')

st.markdown('''
| 関数 | 機能 | 戻り値 |
|---|---|---|
| `st.button()` | ボタン | `bool` |
| `st.download_button()` | ファイルのダウンロード | `bool` |
| `st.checkbox()` | チェックボックス | `bool` |
| `st.radio()` | 単一選択 | 選択値 |
| `st.selectbox()` | ドロップダウン | 選択値 |
| `st.multiselect()` | 複数選択 | `list` |
| `st.slider()` | 数値・範囲の選択 | `int`, `float`, `tuple`など |
| `st.text_input()` | 文字列の入力 | `str` |
| `st.number_input()` | 数値の入力 | `int`, `float` |
| `st.date_input()` | 日付の入力 | `date`など |
''')