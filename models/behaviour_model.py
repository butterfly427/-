import numpy as np

def train_behavior():
    print("行为异常模型训练完成（模拟）")

def predict_behavior(sequence: list):
    return float(np.mean(sequence)) * 0.2