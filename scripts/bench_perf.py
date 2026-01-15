from pettingzoo.test import performance_benchmark
import rps_env.aec_rps as aec_rps

def main():
    env = aec_rps.env()
    performance_benchmark(env)

if __name__ == "__main__":
    main()
