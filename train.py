def run_train():
    print("=" * 60)
    print("开始训练：三模态风险检测模型 + 融合评分模型")
    print("=" * 60)

    # 1. 文本模型训练
    print("\n[1/4] 训练文本毒性检测模型...")
    from models.text_model import train_text
    train_text()

    # 2. 行为模型训练
    print("\n[2/4] 训练用户行为异常检测模型...")
    from models.behaviour_model import train_behavior
    train_behavior()

    # 3. 社交模型训练
    print("\n[3/4] 训练社交网络攻击检测模型...")
    from models.social_model import train_social
    train_social()

    # 4. 多模态融合训练（XGBoost）
    print("\n[4/4] 训练多模态融合信用评分模型...")
    from fusion.train_fusion import train_fusion
    train_fusion()

    print("\n" + "=" * 60)
    print("✅ 全部训练完成！模型已保存到本地")
    print("✅ 创新点4、技术点4 已完成")
    print("=" * 60)
    return {"status": "success", "msg": "全部模型训练完成"}

if __name__ == "__main__":
    run_train()