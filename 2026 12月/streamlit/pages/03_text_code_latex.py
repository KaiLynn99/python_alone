import streamlit as st

# Streamlit - Code & LaTeX

st.title('📐 ソースコードと数式の表示')
st.caption('売上分析におけるコードと数式の活用')

st.divider()


## 1. ソースコードの表示

st.header('① ソースコードの表示')

#### code() : ソースコードをコードブロックとして表示する
#### language : プログラミング言語を指定する

### SQL

st.subheader('● 商品別売上の集計（SQL）')

sql_code = '''
SELECT
    product_name,
    SUM(sales) AS total_sales
FROM sales_data
GROUP BY product_name;
'''

st.code(sql_code, language='sql')

st.caption('商品ごとの売上合計を集計するSQL文')

st.divider()


## 2. 数式の表示

st.header('② LaTeXによる数式の表示')

#### latex() : LaTeX形式で数式を表示する
#### r : バックスラッシュをそのまま扱うRaw String

### LaTeXの基本記法

#### \frac{a}{b} : 分数
#### \sqrt{x}   : 平方根
#### \sum       : 総和
#### \bar{x}    : 平均値などを表す上線
#### \sigma     : 母標準偏差を表す記号
#### ^          : 上付き文字
#### _          : 下付き文字


### ピタゴラスの定理

st.subheader('● ピタゴラスの定理')

st.latex(r'a^2 + b^2 = c^2')

st.divider()


### 平均値

st.subheader('● 平均売上の計算式')

st.latex(r'\bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i')

st.markdown('''
- `n`：データ数
- `x_i`：各売上データ
- `x̄`：平均売上
''')

st.caption('売上の合計をデータ数で割ることで平均値を求める。')

st.divider()


### 母標準偏差

st.subheader('● 売上のばらつき')

st.latex(
    r'\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\mu)^2}'
)

st.markdown('''
- `N`：母集団のデータ数
- `μ`：母平均
- `σ`：母標準偏差
''')

st.caption('標準偏差が大きいほど、データのばらつきが大きい。')

st.divider()


## 3. 注意点

st.header('③ 学習のポイント')

st.markdown('''
- **code()**：ソースコードを表示する機能
- **latex()**：数式を表示する機能
- コードの実行や数式の計算を行う機能ではない。
''')