"""兼容旧命令 python run_visual.py 1，动作与记录都由 run_with_record 执行。"""
import sys

from run_with_record import main

if __name__ == "__main__":
    main(["--visual", *sys.argv[1:]])
