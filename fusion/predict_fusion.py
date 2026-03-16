import xgboost as xgb
import numpy as np

try:
    model = xgb.XGBClassifier()
    model.load_model("fusion_model.json")
except:
    model = None

def fusion_predict(text_score, behavior_score, social_score):
    if model is None:
        risk = (text_score + behavior_score + social_score) / 3
    else:
        X = np.array([[text_score, behavior_score, social_score]])
        risk = model.predict_proba(X)[0][1]

    credit = 100 - int(risk * 100)
    return max(0, credit)