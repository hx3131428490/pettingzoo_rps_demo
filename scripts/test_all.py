from pettingzoo.test import api_test, parallel_api_test, seed_test, parallel_seed_test
from pettingzoo.test import max_cycles_test
from pettingzoo.butterfly import pistonball_v6
from pettingzoo.test import performance_benchmark
from pettingzoo.test import test_save_obs

def test_api():
    env = pistonball_v6.env()
    api_test(env, num_cycles=1000, verbose_progress=False)

def test_parallel_api():
    env = pistonball_v6.parallel_env()
    parallel_api_test(env, num_cycles=1000)

def test_seed():
    env_fn = pistonball_v6.env
    seed_test(env_fn, num_cycles=10)

    # or for parallel environments
    parallel_env_fn = pistonball_v6.parallel_env
    parallel_seed_test(parallel_env_fn)

def test_max_cycles():
    max_cycles_test(pistonball_v6)

def test_benchmark():
    env = pistonball_v6.env()
    performance_benchmark(env)

def test_obs_save():
    env = pistonball_v6.env()
    test_save_obs(env)


def main():
    test_api()
    test_parallel_api()
    test_seed()
    test_max_cycles()
    test_benchmark()
    test_obs_save()



if __name__ == "__main__":
    main()
