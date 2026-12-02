import streamlit as st

# Streamlit - Markdown

st.title('📊 商品別売上分析レポート')
st.caption('Markdownの基本文法と応用実習')

st.divider()


## 1. タイトルと文字の強調

st.header('① タイトルと文字の強調')

### 見出し

st.subheader('● 見出しの大きさ')

#### # の数が多いほど見出しが小さくなる

st.markdown('# 売上分析')
st.markdown('## 商品別の売上')
st.markdown('### 分析結果')


### 文字の装飾

st.subheader('● 文字の装飾')

st.markdown('**売上合計：3,500万円**')     # 太字
st.markdown('*学習用のサンプルデータ*')     # 斜体
st.markdown('~~修正前の分析結果~~')         # 取り消し線

#### インラインコード : バッククォート（`）

st.markdown('売上の合計は `sum()` で計算できる。')

st.divider()


## 2. リストの作成

st.header('② リストの作成')

### 順序なしリスト

st.subheader('● 分析対象')
st.caption('順序なしリスト：- を使用する')

st.markdown('''
- ノートPC
- モニター
- キーボード
''')


### 順序付きリスト

st.subheader('● 分析手順')
st.caption('順序付きリスト：数字を使用する')

st.markdown('''
1. 売上データの収集
2. データの前処理
3. 商品別売上の集計
4. 分析結果の可視化
''')

st.divider()


## 3. 文字色と絵文字

st.header('③ 文字色と絵文字')

### 文字色の指定

st.subheader('● 売上状況の表示例')

#### :color[テキスト] : Streamlit独自の色指定

st.markdown(':green[▲ 売上増加]')
st.markdown(':blue[― 売上維持]')
st.markdown(':red[▼ 売上減少]')


### 太字と文字色

st.subheader('● 太字と文字色の組み合わせ')

st.markdown('**:blue[売上分析レポート]**')


### 絵文字

st.subheader('● 絵文字の活用')

#### :絵文字名: で絵文字を表示する

st.markdown('データ分析 :bar_chart:')
st.markdown('売上予測 :robot:')
st.markdown('目標達成 :partying:')

st.divider()


## 4. 引用と区切り線

st.header('④ 引用と区切り線')

### 引用

st.subheader('● 分析結果のまとめ')

#### > : 引用文を表示する

st.markdown('''
> ノートPCの売上が最も高い。
> 商品別の売上を比較することで、
> 販売状況を把握できる。
''')


### 区切り線

#### --- : Markdownによる区切り線

st.markdown('---')


## 5. Markdownによる表の作成

st.header('⑤ 商品別売上データ')

#### |     : 列の区切り
#### :---  : 左揃え
#### :---: : 中央揃え
#### ---:  : 右揃え

st.markdown('''
| 商品名 | 売上（万円） | 順位 |
|:---|---:|:---:|
| ノートPC | 1,500 | 1 |
| モニター | 1,200 | 2 |
| キーボード | 800 | 3 |
| **合計** | **3,500** | - |
''')

st.caption('※ 学習用のサンプルデータ')

st.divider()


## 6. 外部サイトへのリンク

st.header('⑥ 🔗 参考資料')

#### [表示名](URL) : ハイパーリンクを作成する

st.markdown('[Streamlit公式サイト](https://streamlit.io)')
st.markdown('[Streamlit公式ドキュメント](https://docs.streamlit.io)')