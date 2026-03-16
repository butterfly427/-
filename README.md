
---

## 文件功能说明（重点）
### backend 核心文件作用
1. **main.py**
   启动后端服务，提供 API 接口，实现前后端通信。

2. **train.py**
   总训练入口，一键训练：
   - 文本模型
   - 行为模型
   - 社交模型
   - XGBoost 多模态融合模型

3. **predict.py**
   接收用户数据 → 调用三个模型 → 输出最终信用评分。

4. models/ 文件夹
   存放文本、行为、社交三个AI检测模型。

5. fusion/ 文件夹
   实现多模态融合与信用评分计算（项目核心创新）。

---

## GitHub 上传说明
### ✅ 必须上传
- backend/ 整个文件夹
- game-platform/ 整个前端文件夹
- README.md
- requirements.txt

### ❌ 不需要上传（已自动忽略）
- 模型权重文件（.h5、.pt、.json）
- __pycache__ 缓存文件
- 数据集、日志、临时文件
- 虚拟环境 venv/

---

## 本地运行步骤
### 1. 安装后端依赖
```bash
cd backend
pip install -r requirements.txt