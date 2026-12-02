import streamlit as st
import pandas as pd

# Streamlit - Metrics

st.title('📊 売上分析とKPI')
st.caption('重要な指標と前月からの変化を表示する')

st.divider()


## 1. Metricの基本

st.header('① Metricの基本')

#### metric() : 重要な指標（KPI）を表示する
#### label : 指標名
#### value : 現在の値
#### delta : 変化量
#### delta_color : 変化量の色
#### help : 補足説明

st.metric(
    label='売上合計',
    value='3,500万円',
    delta='300万円'
)

st.metric(
    label='販売数量',
    value='75個',
    delta='-5個'
)

st.divider()


## 2. 変化量の表示

st.header('② 変化量の表示')

### 増加
st.subheader('● 増加')
st.metric('売上金額', '3,500万円', '300万円')

### 減少
st.subheader('● 減少')
st.metric('販売数量', '75個', '-5個')

### 変化なし
st.subheader('● 変化なし')
st.metric('在庫数', '100個', '0個')

st.divider()


## 3. 変化量の色を設定

st.header('③ Delta Colorの設定')

### normal

#### 正の値は緑色、負の値は赤色

st.subheader('● normal')

st.metric(
    '売上金額',
    '3,500万円',
    '300万円',
    delta_color='normal'
)


### inverse

#### 正の値は赤色、負の値は緑色

st.subheader('● inverse')

st.metric(
    '不良率',
    '2%',
    '-1pt',
    delta_color='inverse'
)

st.caption('不良率の低下は改善を意味する。')


### off

#### 変化量を灰色で表示する

st.subheader('● off')

st.metric(
    '訪問者数',
    '1,500人',
    '200人',
    delta_color='off'
)

st.divider()


## 4. 月別売上データの分析

st.header('④ 月別売上のKPI')

### DataFrameの作成

df = pd.DataFrame({
    '月': ['1月', '2月', '3月', '4月'],
    '売上': [2800, 3000, 3200, 3500]
})


### 前月比の計算

#### iloc[-1] : 最後の行
#### iloc[-2] : 最後から2番目の行

current = df['売上'].iloc[-1]
previous = df['売上'].iloc[-2]

delta = current - previous


### 分析結果の表示

#### :, : 桁区切り
#### :+, : 符号と桁区切り

st.metric(
    label='4月の売上',
    value=f'{current:,}万円',
    delta=f'{delta:+,}万円'
)

st.dataframe(df, hide_index=True)

st.caption('※ 学習用のサンプルデータ')