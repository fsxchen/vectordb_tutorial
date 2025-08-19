import numpy as np

# 定义余弦相似度函数
def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# 两个向量
vec1 = [1, 2, 3]
vec2 = [2, 4, 6]   # 与 vec1 方向完全相同
vec3 = [-1, -2, -3] # 与 vec1 方向完全相反
vec4 = [1, 0, 0]   # 不同方向

print("cos(vec1, vec2) =", cosine_similarity(vec1, vec2))  # ~1
print("cos(vec1, vec3) =", cosine_similarity(vec1, vec3))  # ~-1
print("cos(vec1, vec4) =", cosine_similarity(vec1, vec4))  # ~0.27