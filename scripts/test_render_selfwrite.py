import time
from pettingzoo.butterfly import pistonball_v6

# 1. 实例化环境，务必指定 render_mode="human"
# 注意：这里我们直接创建实例，而不是像 render_test 那样传函数
env = pistonball_v6.env(render_mode="human")

env.reset()

# 2. 手动编写循环 (AEC 模式)
try:
    for agent in env.agent_iter():
        observation, reward, termination, truncation, info = env.last()

        if termination or truncation:
            action = None
        else:
            # 这里使用随机动作，后续可以换成你的智能体模型
            action = env.action_space(agent).sample()

        env.step(action)

        # 3. 【关键】在这里控制速度
        # Pistonball 比较快，建议 0.05s 左右
        time.sleep(0.05)

except KeyboardInterrupt:
    print("用户手动停止演示")
finally:
    env.close()