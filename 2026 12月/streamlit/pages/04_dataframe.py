import streamlit as st
import pandas as pd

# Streamlit - DataFrame & Table

st.title('📊 売上データの表示と比較')
st.caption('DataFrameと静的テーブルの活用')

st.divider()


## 1. DataFrameの表示

st.header('① DataFrameの基本')

#### dataframe() : 並べ替えやスクロールが可能な表を表示する

df = pd.DataFrame({
    '商品名': ['ノートPC', 'モニター', 'キーボード'],
    '売上': [1500, 1200, 800],
    '販売数': [15, 20, 40]
})


### 基本表示

st.subheader('● 基本表示')
st.dataframe(df)


### 表の幅を調整

st.subheader('● 表の幅を調整')

#### width='stretch' : 表示領域の幅に合わせる
#### width=500 : 幅を500pxに指定する

st.caption('表示領域の幅に合わせる')
st.dataframe(df, width='stretch')

st.caption('幅を500pxに指定する')
st.dataframe(df, width=500)


### インデックスの非表示

st.subheader('● インデックスの非表示')

#### hide_index=True : 行番号を非表示にする

st.dataframe(df, hide_index=True)

st.divider()


## 2. 列ごとの表示形式

st.header('② 列の表示形式を設定')

#### column_config : 列名や表示形式を設定する
#### NumberColumn : 数値型の列を設定する
#### %d : 整数として表示する

st.dataframe(
    df,
    hide_index=True,
    column_config={
        '商品名': '商品',
        '売上': st.column_config.NumberColumn(
            '売上金額',
            format='%d 万円'
        ),
        '販売数': st.column_config.NumberColumn(
            '販売数量',
            format='%d 個'
        )
    }
)

st.caption('元のデータを変更せず、表示形式のみを設定できる。')

st.divider()


## 3. 静的テーブルの表示

st.header('③ 静的テーブル')

#### table() : 並べ替えなどの操作ができない静的な表を表示する

st.subheader('● 商品別売上ランキング')

df_static = pd.DataFrame({
    '順位': [1, 2, 3],
    '商品名': ['ノートPC', 'モニター', 'キーボード'],
    '売上（万円）': [1500, 1200, 800]
})

st.table(df_static)

st.divider()


## 4. DataFrameとTableの比較

st.header('④ dataframe()とtable()の違い')

st.markdown('''
| 比較項目 | `st.dataframe()` | `st.table()` |
|:---|:---:|:---:|
| 表示形式 | 動的な表 | 静的な表 |
| 並べ替え | ○ | × |
| スクロール | ○ | × |
| データ探索 | ○ | △ |
| 主な用途 | データ分析 | 結果の要約 |
''')

st.markdown('''
**📌 使い分け**

- データを探索・比較する場合：`st.dataframe()`
- 分析結果を簡潔にまとめる場合：`st.table()`
''')

st.caption('※ 学習用のサンプルデータ')