def run_predict(user_data):
    user_id = user_data.get("user_id", "unknown")
    text = user_data.get("text", "")
    behavior = user_data.get("behavior", [])
    social = user_data.get("social", {})

    # 三个模型分别预测
    from models.text_model import predict_text
    from models.behaviour_model import predict_behavior
    from models.social_model import predict_social
    from fusion.predict_fusion import fusion_predict

    text_score = predict_text(text)
    behavior_score = predict_behavior(behavior)
    social_score = predict_social(social)

    # 融合 → 输出最终信用分
    credit_score = fusion_predict(text_score, behavior_score, social_score)

    print(f"\n用户 {user_id} 综合评分：{credit_score} 分")
    print(f"文本风险：{text_score:.2f} | 行为异常：{behavior_score:.2f} | 社交风险：{social_score:.2f}")
    return credit_score