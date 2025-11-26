"""
UI 시스템
HUD, 인벤토리, 메뉴 등의 UI 요소를 관리합니다.
"""
import arcade
from game.constants import (
    UI_MARGIN, HEALTH_BAR_WIDTH, HEALTH_BAR_HEIGHT,
    EXP_BAR_WIDTH, EXP_BAR_HEIGHT,
    COLOR_HEALTH_BAR, COLOR_HEALTH_BG,
    COLOR_EXP_BAR, COLOR_EXP_BG, COLOR_UI_TEXT,
    MOBILE_BUTTON_SIZE, MOBILE_BUTTON_MARGIN
)


class UI:
    """UI 관리 클래스"""
    
    def __init__(self, window_width, window_height):
        self.window_width = window_width
        self.window_height = window_height
        self.show_inventory = False
        self.inventory_items = []
        
        # 모바일 감지 (간단한 방법)
        self.is_mobile = window_width < 800  # 화면 너비로 판단
        
    def update_window_size(self, width, height):
        """윈도우 크기 업데이트"""
        self.window_width = width
        self.window_height = height
        self.is_mobile = width < 800
    
    def draw_hud(self, player):
        """HUD를 그립니다 (체력바, 경험치바, 레벨)"""
        # 배경 박스
        box_height = HEALTH_BAR_HEIGHT + EXP_BAR_HEIGHT + UI_MARGIN * 3 + 30
        box_cx = HEALTH_BAR_WIDTH / 2 + UI_MARGIN
        box_cy = self.window_height - box_height / 2 - UI_MARGIN
        box_width = HEALTH_BAR_WIDTH + UI_MARGIN * 2
        arcade.draw_lrbt_rectangle_filled(
            box_cx - box_width / 2,
            box_cx + box_width / 2,
            box_cy - box_height / 2,  # bottom
            box_cy + box_height / 2,  # top
            (0, 0, 0, 200)  # 반투명 검정
        )
        
        # 체력바
        hp_percentage = player.current_hp / player.max_hp if player.max_hp > 0 else 0
        hp_bar_x = UI_MARGIN * 2
        hp_bar_y = self.window_height - UI_MARGIN - HEALTH_BAR_HEIGHT / 2 - 10
        
        # 체력바 배경
        arcade.draw_lrbt_rectangle_filled(
            hp_bar_x - HEALTH_BAR_WIDTH / 2,
            hp_bar_x + HEALTH_BAR_WIDTH / 2,
            hp_bar_y - HEALTH_BAR_HEIGHT / 2,  # bottom
            hp_bar_y + HEALTH_BAR_HEIGHT / 2,  # top
            COLOR_HEALTH_BG
        )
        
        # 체력바
        hp_bar_width = HEALTH_BAR_WIDTH * hp_percentage
        arcade.draw_lrbt_rectangle_filled(
            hp_bar_x - hp_bar_width / 2,
            hp_bar_x + hp_bar_width / 2,
            hp_bar_y - HEALTH_BAR_HEIGHT / 2,  # bottom
            hp_bar_y + HEALTH_BAR_HEIGHT / 2,  # top
            COLOR_HEALTH_BAR
        )
        
        # 체력 텍스트
        hp_text = f"HP: {int(player.current_hp)}/{int(player.max_hp)}"
        arcade.draw_text(
            hp_text,
            hp_bar_x, hp_bar_y + HEALTH_BAR_HEIGHT / 2 + 5,
            COLOR_UI_TEXT, 14,
            anchor_x="left"
        )
        
        # 경험치바
        exp_percentage = player.xp / player.xp_to_next_level if player.xp_to_next_level > 0 else 0
        exp_bar_x = UI_MARGIN * 2
        exp_bar_y = hp_bar_y - HEALTH_BAR_HEIGHT / 2 - EXP_BAR_HEIGHT / 2 - UI_MARGIN - 10
        
        # 경험치바 배경
        arcade.draw_lrbt_rectangle_filled(
            exp_bar_x - EXP_BAR_WIDTH / 2,
            exp_bar_x + EXP_BAR_WIDTH / 2,
            exp_bar_y - EXP_BAR_HEIGHT / 2,  # bottom
            exp_bar_y + EXP_BAR_HEIGHT / 2,  # top
            COLOR_EXP_BG
        )
        
        # 경험치바
        exp_bar_width = EXP_BAR_WIDTH * exp_percentage
        arcade.draw_lrbt_rectangle_filled(
            exp_bar_x - exp_bar_width / 2,
            exp_bar_x + exp_bar_width / 2,
            exp_bar_y - EXP_BAR_HEIGHT / 2,  # bottom
            exp_bar_y + EXP_BAR_HEIGHT / 2,  # top
            COLOR_EXP_BAR
        )
        
        # 레벨 텍스트
        level_text = f"Level {player.level} | XP: {player.xp}/{player.xp_to_next_level}"
        arcade.draw_text(
            level_text,
            exp_bar_x, exp_bar_y - EXP_BAR_HEIGHT / 2 - 18,
            COLOR_UI_TEXT, 12,
            anchor_x="left"
        )
    
    def draw_mobile_controls(self):
        """모바일용 가상 컨트롤을 그립니다"""
        if not self.is_mobile:
            return
        
        # 공격 버튼 (오른쪽 하단)
        attack_button_x = self.window_width - MOBILE_BUTTON_MARGIN - MOBILE_BUTTON_SIZE / 2
        attack_button_y = MOBILE_BUTTON_MARGIN + MOBILE_BUTTON_SIZE / 2
        
        arcade.draw_circle_filled(
            attack_button_x, attack_button_y,
            MOBILE_BUTTON_SIZE / 2,
            (255, 0, 0, 150)  # 반투명 빨강
        )
        arcade.draw_text(
            "A",
            attack_button_x, attack_button_y,
            arcade.color.WHITE, 24,
            anchor_x="center", anchor_y="center"
        )
        
        # 인벤토리 버튼 (공격 버튼 위)
        inv_button_y = attack_button_y + MOBILE_BUTTON_SIZE + MOBILE_BUTTON_MARGIN
        arcade.draw_circle_filled(
            attack_button_x, inv_button_y,
            MOBILE_BUTTON_SIZE / 2,
            (0, 0, 255, 150)  # 반투명 파랑
        )
        arcade.draw_text(
            "I",
            attack_button_x, inv_button_y,
            arcade.color.WHITE, 24,
            anchor_x="center", anchor_y="center"
        )
    
    def draw_inventory(self, inventory):
        """인벤토리를 그립니다"""
        if not self.show_inventory:
            return
        
        # 인벤토리 배경
        inv_width = 300
        inv_height = 400
        inv_x = self.window_width / 2
        inv_y = self.window_height / 2
        
        arcade.draw_lrbt_rectangle_filled(
            inv_x - inv_width / 2,
            inv_x + inv_width / 2,
            inv_y - inv_height / 2,  # bottom
            inv_y + inv_height / 2,  # top
            (50, 50, 50, 230)
        )
        
        # 인벤토리 제목
        arcade.draw_text(
            "인벤토리",
            inv_x, inv_y + inv_height / 2 - 30,
            COLOR_UI_TEXT, 24,
            anchor_x="center"
        )
        
        # 아이템 목록
        if not inventory.items:
            arcade.draw_text(
                "비어있음",
                inv_x, inv_y,
                COLOR_UI_TEXT, 16,
                anchor_x="center", anchor_y="center"
            )
        else:
            y_offset = inv_height / 2 - 80
            for i, item in enumerate(inventory.items[:10]):  # 최대 10개 표시
                item_text = f"{i+1}. {item['name']} x{item['count']}"
                arcade.draw_text(
                    item_text,
                    inv_x - inv_width / 2 + 20,
                    inv_y + y_offset - i * 25,
                    COLOR_UI_TEXT, 14,
                    anchor_x="left"
                )
        
        # 닫기 안내
        arcade.draw_text(
            "I 키로 닫기",
            inv_x, inv_y - inv_height / 2 + 20,
            COLOR_UI_TEXT, 14,
            anchor_x="center"
        )
    
    def draw_game_over(self):
        """게임 오버 화면을 그립니다"""
        # 반투명 배경
        arcade.draw_lrbt_rectangle_filled(
            0,
            self.window_width,
            0,  # bottom
            self.window_height,  # top
            (0, 0, 0, 200)
        )
        
        # 게임 오버 텍스트
        arcade.draw_text(
            "게임 오버",
            self.window_width / 2, self.window_height / 2 + 50,
            COLOR_UI_TEXT, 48,
            anchor_x="center", anchor_y="center",
            bold=True
        )
        
        arcade.draw_text(
            "R 키로 재시작",
            self.window_width / 2, self.window_height / 2 - 50,
            COLOR_UI_TEXT, 24,
            anchor_x="center", anchor_y="center"
        )
    
    def get_mobile_attack_button_bounds(self):
        """모바일 공격 버튼의 범위를 반환합니다"""
        if not self.is_mobile:
            return None
        
        x = self.window_width - MOBILE_BUTTON_MARGIN - MOBILE_BUTTON_SIZE / 2
        y = MOBILE_BUTTON_MARGIN + MOBILE_BUTTON_SIZE / 2
        radius = MOBILE_BUTTON_SIZE / 2
        
        return (x, y, radius)
    
    def get_mobile_inventory_button_bounds(self):
        """모바일 인벤토리 버튼의 범위를 반환합니다"""
        if not self.is_mobile:
            return None
        
        x = self.window_width - MOBILE_BUTTON_MARGIN - MOBILE_BUTTON_SIZE / 2
        y = MOBILE_BUTTON_MARGIN + MOBILE_BUTTON_SIZE / 2 + MOBILE_BUTTON_SIZE + MOBILE_BUTTON_MARGIN
        radius = MOBILE_BUTTON_SIZE / 2
        
        return (x, y, radius)

