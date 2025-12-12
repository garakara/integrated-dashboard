## Kaggle Projects

### Titanic - Machine Learning from Disaster
- **Score**: 0.775 (上位35%)
- **Notebook**: [リンク](https://www.kaggle.com/code/garakara/titanic-analysis)
- **使用技術**: RandomForest, GradientBoosting, アンサンブル
- **特徴量**: タイトル抽出、家族サイズ、など10種類
```

---

## **🎯 午後のタスク: 統合ダッシュボード**

### **目標: 家計簿 + 投資ツールを1つに統合**

---

### **構成案:**
```
integrated-dashboard/
├── app.py              # メインアプリ
├── pages/
│   ├── 1_家計簿.py
│   ├── 2_投資.py
│   └── 3_統合レポート.py
├── src/
│   ├── household/     # 家計簿ロジック
│   └── portfolio/     # 投資ロジック
└── data/
    ├── household.csv
    └── portfolio.csv