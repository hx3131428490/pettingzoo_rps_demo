from pettingzoo.test import api_test, parallel_api_test
from rps_env import aec_rps, parallel_rps
from pettingzoo.butterfly import pistonball_v6


def main():
    env = pistonball_v6.env()
    api_test(env, num_cycles=100)

    env = pistonball_v6.parallel_env()
    parallel_api_test(env, num_cycles=100)

if __name__ == "__main__":
    main()
