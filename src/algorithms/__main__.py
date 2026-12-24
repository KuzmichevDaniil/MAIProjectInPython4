import sys

from .benchmark import benchmark_run
from .errors import AlgorithmsErrors

if __name__ == "__main__":
    try:
        benchmark_run()
    except AlgorithmsErrors as err:
        print(err, file=sys.stderr)
        sys.exit(1)
