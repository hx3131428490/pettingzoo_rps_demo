from rps_env import aec_rps

def main():
    env = aec_rps.env(render_mode="human")
    env.reset(seed=42)

    for agent in env.agent_iter():
        observation, reward, termination, truncation, info = env.last()
        if termination or truncation:
            action = None
        else:
            action = env.action_space(agent).sample()
        env.step(action)

    env.close()

if __name__ == "__main__":
    main()