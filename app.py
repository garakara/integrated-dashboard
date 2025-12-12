import streamlit as st

# ページ設定
st.set_page_config(
    page_title="統合ダッシュボード",
    page_icon="📊",
    layout="wide"
)

# タイトル
st.title("📊 統合ダッシュボード")

st.markdown("""
## 機能一覧

### 1. 💰 家計簿分析
- カテゴリ別支出集計
- 月次レポート
- 使いすぎ警告

### 2. 📈 投資リバランス
- ポートフォリオ分析
- リバランス推奨案
- 資産配分の可視化

### 3. 📋 統合レポート
- 資産全体の概要
- 収支バランス
- 今月の目標達成度
""")

# サイドバー
st.sidebar.success("上のメニューからページを選択してください")

# サマリー(簡易版)
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("今月の支出", "¥250,000")

with col2:
    st.metric("投資資産", "¥3,000,000")

with col3:
    st.metric("資産合計", "¥3,250,000")