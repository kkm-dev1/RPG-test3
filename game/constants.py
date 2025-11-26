"""
게임 상수 정의
모바일과 PC 모두를 고려한 설정값들
"""
import arcade

# 화면 크기 설정 (웹에서는 반응형으로 조정됨)
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Web RPG Game"

# 타일 크기
TILE_SIZE = 64
SPRITE_SCALING = 1.0

# 플레이어 설정
PLAYER_SPEED = 5
PLAYER_START_HP = 100
PLAYER_START_LEVEL = 1
PLAYER_START_XP = 0

# 적 설정
ENEMY_SPEED = 2
ENEMY_HP = 30
ENEMY_XP_REWARD = 10
ENEMY_ATTACK_DAMAGE = 10

# 전투 설정
ATTACK_COOLDOWN = 0.5  # 공격 쿨다운 (초)
ATTACK_RANGE = 80  # 공격 범위 (픽셀)

# UI 설정
UI_MARGIN = 10
HEALTH_BAR_WIDTH = 200
HEALTH_BAR_HEIGHT = 20
EXP_BAR_WIDTH = 200
EXP_BAR_HEIGHT = 15

# 색상 정의
COLOR_HEALTH_BAR = arcade.color.RED
COLOR_HEALTH_BG = arcade.color.DARK_RED
COLOR_EXP_BAR = arcade.color.BLUE
COLOR_EXP_BG = arcade.color.DARK_BLUE
COLOR_UI_TEXT = arcade.color.WHITE

# 모바일 컨트롤 설정
MOBILE_BUTTON_SIZE = 60
MOBILE_BUTTON_MARGIN = 20
MOBILE_JOYSTICK_SIZE = 150
MOBILE_JOYSTICK_KNOB_SIZE = 40

