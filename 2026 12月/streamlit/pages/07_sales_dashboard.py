import streamlit as st
import pandas as pd

# Streamlit - Sales Dashboard

st.title('📊 月別売上分析ダッシュボード')
st.caption('Streamlit Data Elementsの総合実習')

st.divider()


## 1. 分析データの作成

### 月別・商品別の売上データ

df = pd.DataFrame({
    '月': ['1月', '2月', '3月', '4月', '5月', '6月'],
    'ノートPC': [1100, 1200, 1300, 1500, 1600, 1700],
    'モニター': [900, 950, 1050, 1200, 1250, 1300],
    'キーボード': [800, 850, 850, 800, 850, 900]
})


### 売上データの集計

#### axis=1 : 行方向に集計する

df['売上合計'] = df[
    ['ノートPC', 'モニター', 'キーボード']
].sum(axis=1)

total_sales = df['売上合計'].sum()
avg_sales = df['売上合計'].mean()

current_sales = df['売上合計'].iloc[-1]
previous_sales = df['売上合計'].iloc[-2]

delta_sales = current_sales - previous_sales


## 2. 重要指標（KPI）の表示

st.header('① 売上の主要指標')

col1, col2, col3 = st.columns(3)

col1.metric(
    label='総売上',
    value=f'{total_sales:,}万円'
)

col2.metric(
    label='月平均売上',
    value=f'{avg_sales:,.1f}万円'
)

col3.metric(
    label='6月の売上',
    value=f'{current_sales:,}万円',
    delta=f'{delta_sales:+,}万円'
)

st.divider()


## 3. 月別売上データ

st.header('② 月別売上データ')

st.dataframe(
    df,
    width='stretch',
    hide_index=True
)

st.caption('単位：万円')

st.divider()


## 4. 売上の可視化

st.header('③ 月別売上の推移')

#### bar_chart() : 棒グラフを表示する
#### set_index() : 指定した列をインデックスに設定する

st.bar_chart(
    df.set_index('月')['売上合計']
)

st.caption('月ごとの売上の変化を視覚的に確認できる。')

st.divider()


## 5. 商品別売上の集計

st.header('④ 商品別売上の比較')

product_sales = pd.DataFrame({
    '商品名': ['ノートPC', 'モニター', 'キーボード'],
    '総売上（万円）': [
        df['ノートPC'].sum(),
        df['モニター'].sum(),
        df['キーボード'].sum()
    ]
})

st.table(product_sales)

st.divider()


## 6. 分析結果

st.header('⑤ 分析結果のまとめ')

st.markdown(f'''
- **総売上**：{total_sales:,}万円
- **月平均売上**：{avg_sales:,.1f}万円
- **6月の売上**：{current_sales:,}万円
- **前月からの変化**：{delta_sales:+,}万円
''')

st.caption('※ 本データは学習用のサンプルデータである。')