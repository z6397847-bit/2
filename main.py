# -*- coding: utf-8 -*-
"""
T0 Trading App - 入口文件
Buildozer要求入口点必须是main.py
"""

import traceback
import sys

def main():
    try:
        from mobile_app import T0App
        T0App().run()
    except Exception as e:
        # 记录错误到文件（用于调试）
        error_msg = f"App crashed: {e}\n{traceback.format_exc()}"
        print(error_msg)
        try:
            with open('/sdcard/t0app_error.log', 'w') as f:
                f.write(error_msg)
        except:
            pass
        raise

if __name__ == '__main__':
    main()
