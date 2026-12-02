import streamlit as st
import pandas as pd

# Streamlit - Text Elements


## 1. タイトルの表示

#### title() : メインタイトル
#### header() : セクションの見出し
#### subheader() : 小見出し

st.title('データ分析レポート')
st.header('1. 分析概要')
st.subheader('1-1. 分析目的')


## 2. テキストの表示

#### text() : 通常の文字列を表示
#### caption() : 補足情報を表示

st.text('商品別の売上データを分析する。')
st.caption('学習用のサンプルデータを使用')


## 3. write()の活用

#### データ型に応じて表示形式が変わる

st.header('2. 分析データ')

### 文字列・数値・リスト

st.write('売上データ分析')
st.write(1500)
st.write([1200, 1500, 1800])


### 辞書（Dictionary）

st.write({
    '分析対象': '商品別売上',
    '分析期間': '1月〜3月',
    'データ数': 3
})


### DataFrame

df = pd.DataFrame({
    '商品名': ['ノートPC', 'モニター', 'キーボード'],
    '売上': [1500, 1200, 800]
})

st.write(df)


## 4. ページの移動

#### button() : クリックした実行時にTrueを返す
#### switch_page() : 指定したページに移動する

if st.button('Markdownの学習ページへ移動'):
    st.switch_page('pages/02_text_markdown.py')