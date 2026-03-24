@echo off
chcp 65001 >nul
echo ========================================
echo        射杀老鼠游戏
echo ========================================
echo.
echo 正在启动游戏...
echo.
python kill_mouse_game.py
if %errorlevel% neq 0 (
    echo.
    echo 错误：游戏启动失败！
    echo 请确保已安装 Python 和 Pygame 库
    echo 运行 pip install pygame 安装依赖
    echo.
    pause
)
