import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.title("📋 統合レポート")

# データ読み込み(簡易版)
household_total = 250000  # 家計簿データから
investment_total = 3000000  # 投資データから

total_assets = household_total + investment_total

# サマリー
col1, col2 = st.columns(2)

with col1:
    st.subheader("収支サマリー")
    
    # 収支グラフ
    fig = go.Figure(data=[
        go.Bar(name='収入', x=['今月'], y=[400000]),
        go.Bar(name='支出', x=['今月'], y=[250000]),
        go.Bar(name='投資', x=['今月'], y=[50000])
    ])
    
    fig.update_layout(barmode='group', height=300)
    st.plotly_chart(fig, use_container_width=True)
    
    st.write(f"**貯蓄率**: {(150000/400000)*100:.1f}%")

with col2:
    st.subheader("資産構成")
    
    # 円グラフ
    fig = go.Figure(data=[go.Pie(
        labels=['投資資産', '現金'],
        values=[3000000, 500000]
    )])
    
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)

# 月次推移(ダミーデータ)
st.subheader("月次推移")

months = ['10月', '11月', '12月']
expenses = [230000, 245000, 250000]
investments = [2800000, 2900000, 3000000]

fig = go.Figure()
fig.add_trace(go.Scatter(x=months, y=expenses, name='支出', mode='lines+markers'))
fig.add_trace(go.Scatter(x=months, y=investments, name='投資資産', yaxis='y2', mode='lines+markers'))

fig.update_layout(
    yaxis=dict(title='支出 (円)'),
    yaxis2=dict(title='投資資産 (円)', overlaying='y', side='right'),
    height=400
)

st.plotly_chart(fig, use_container_width=True)