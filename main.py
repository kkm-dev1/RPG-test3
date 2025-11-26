"""
웹 RPG 게임 - 메인 진입점
Python Arcade + PyGBag을 사용한 모바일/PC 호환 웹 게임
"""
import arcade
from game.game_view import GameView
from game.constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE


def main():
    """메인 함수 - PyGBag과 일반 Python 환경 모두에서 동작"""
    # 게임 윈도우 생성
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=True)
    
    # 웹 환경에서 정상 동작하도록 설정
    window.set_vsync(False)
    arcade.set_background_color(arcade.color.BLACK)
    
    # 게임 뷰 생성 및 표시
    game_view = GameView()
    window.show_view(game_view)
    
    # 게임 실행 (PyGBag이 자동으로 웹 환경 처리)
    arcade.run()


if __name__ == "__main__":
    main()

