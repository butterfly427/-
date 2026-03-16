import xgboost as xgb
import numpy as np

def train_fusion():
    X = np.random.rand(500, 3)
    y = np.random.randint(0, 2, 500)

    model = xgb.XGBClassifier(
        max_depth=3,
        learning_rate=0.1,
        n_estimators=100
    )
    model.fit(X, y)
    model.save_model("fusion_model.json")
    print("✅ XGBoost融合模型训练完成并保存")