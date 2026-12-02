import streamlit as st

# Streamlit - Columns

st.title('📊 売上分析とレイアウト')
st.caption('複数の指標や分析結果を横に並べて表示する')

st.divider()


## 1. カラムの基本

st.header('① カラムの均等分割')

#### columns() : 画面を複数の縦方向の領域に分割する
#### columns(3) : 同じ幅の3つのカラムを作成する

col1, col2, col3 = st.columns(3)


### 商品別売上の表示

col1.metric(
    label='ノートPC',
    value='1,500万円',
    delta='200万円'
)

col2.metric(
    label='モニター',
    value='1,200万円',
    delta='150万円'
)

col3.metric(
    label='キーボード',
    value='800万円',
    delta='-50万円'
)

st.caption('複数の指標を横に並べることで比較しやすくなる。')

st.divider()


## 2. カラムの幅を調整

st.header('② カラムの比率を指定')

#### columns([2, 1]) : 画面を2対1の比率で分割する
#### with : 指定したカラム内に表示する

col1, col2 = st.columns([2, 1])


### 左側 : 分析結果

with col1:
    st.subheader('● 分析結果')

    st.markdown('''
    - ノートPCの売上が最も高い。
    - モニターの売上も増加している。
    - キーボードの売上は減少している。
    ''')


### 右側 : 重要な指標

with col2:
    st.subheader('● 売上の要約')

    st.metric(
        label='売上合計',
        value='3,500万円',
        delta='+300万円'
    )

st.divider()


## 3. 学習のポイント

st.header('③ カラムの使い分け')

st.markdown('''
| 記法 | 用途 |
|:---|:---|
| `st.columns(3)` | 同じ幅で指標を比較する |
| `st.columns([2, 1])` | 内容に応じて幅を調整する |
| `col1.metric()` | 指定したカラムに指標を表示する |
| `with col1:` | 指定したカラムに複数の要素を表示する |
''')

st.caption('※ 学習用のサンプルデータ')