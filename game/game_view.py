"""
메인 게임 뷰
모든 게임 로직을 통합하는 메인 뷰 클래스입니다.
"""
import arcade
import math
import random
from game.player import Player
from game.enemy import Enemy
from game.ui import UI
from game.inventory import Inventory
from game.constants import SCREEN_WIDTH, SCREEN_HEIGHT


class GameView(arcade.View):
    """메인 게임 뷰 클래스"""
    
    def __init__(self):
        super().__init__()
        
        # 게임 상태
        self.game_over = False
        
        # 플레이어 초기화
        self.player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.player_sprite_list = arcade.SpriteList()
        self.player_sprite_list.append(self.player)
        
        # 적 리스트
        self.enemy_list = arcade.SpriteList()
        self._spawn_initial_enemies()
        
        # UI 초기화
        self.ui = UI(SCREEN_WIDTH, SCREEN_HEIGHT)
        
        # 인벤토리 초기화
        self.inventory = Inventory()
        
        # 물리 엔진 (충돌 감지용)
        self.physics_engine = None
        
        # 키보드 입력 상태
        self.key_left = False
        self.key_right = False
        self.key_up = False
        self.key_down = False
        
        # 모바일 터치 관련
        self.touch_start_pos = None
        self.touch_current_pos = None
        
        # 배경 색상
        arcade.set_background_color(arcade.color.DARK_GREEN)
        
    def _spawn_initial_enemies(self):
        """초기 적들을 생성합니다"""
        num_enemies = 5
        for _ in range(num_enemies):
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            # 플레이어와 너무 가까이 스폰되지 않도록
            while math.sqrt((x - self.player.center_x)**2 + (y - self.player.center_y)**2) < 150:
                x = random.randint(100, SCREEN_WIDTH - 100)
                y = random.randint(100, SCREEN_HEIGHT - 100)
            
            enemy_type = random.choice(["basic", "basic", "basic", "strong"])  # 75% 기본, 25% 강한 적
            enemy = Enemy(x, y, enemy_type)
            enemy.set_target(self.player)
            self.enemy_list.append(enemy)
    
    def on_draw(self):
        """화면을 그립니다"""
        self.clear()
        
        # 게임 오버 상태가 아니면 게임 요소들 그리기
        if not self.game_over:
            # 적 그리기
            self.enemy_list.draw()
            
            # 플레이어 그리기
            self.player_sprite_list.draw()
            
            # 체력바 그리기 (적 위에)
            for enemy in self.enemy_list:
                if enemy.is_alive:
                    hp_percentage = enemy.current_hp / enemy.max_hp
                    bar_width = 40
                    bar_height = 5
                    bar_x = enemy.center_x
                    bar_y = enemy.center_y + 30
                    
                    # 배경
                    arcade.draw_lrbt_rectangle_filled(
                        bar_x - bar_width / 2,
                        bar_x + bar_width / 2,
                        bar_y - bar_height / 2,  # bottom
                        bar_y + bar_height / 2,  # top
                        arcade.color.DARK_RED
                    )
                    # 체력
                    hp_bar_width = bar_width * hp_percentage
                    arcade.draw_lrbt_rectangle_filled(
                        bar_x - hp_bar_width / 2,
                        bar_x + hp_bar_width / 2,
                        bar_y - bar_height / 2,  # bottom
                        bar_y + bar_height / 2,  # top
                        arcade.color.RED
                    )
            
            # HUD 그리기
            self.ui.draw_hud(self.player)
            
            # 모바일 컨트롤 그리기
            self.ui.draw_mobile_controls()
            
            # 인벤토리 그리기
            self.ui.draw_inventory(self.inventory)
        
        # 게임 오버 화면
        if self.game_over:
            self.ui.draw_game_over()
    
    def on_update(self, delta_time):
        """게임 로직을 업데이트합니다"""
        if self.game_over:
            return
        
        # 플레이어 업데이트
        self.player.update()
        
        # 플레이어 이동 처리
        dx = 0
        dy = 0
        
        if self.key_left:
            dx -= 1
        if self.key_right:
            dx += 1
        if self.key_up:
            dy += 1
        if self.key_down:
            dy -= 1
        
        # 터치 이동 처리 (모바일)
        if self.touch_start_pos and self.touch_current_pos:
            touch_dx = self.touch_current_pos[0] - self.touch_start_pos[0]
            touch_dy = self.touch_current_pos[1] - self.touch_start_pos[1]
            distance = math.sqrt(touch_dx**2 + touch_dy**2)
            
            if distance > 10:  # 최소 거리
                dx = touch_dx / distance
                dy = -touch_dy / distance  # Y축 반전 (화면 좌표계)
        
        self.player.set_movement(dx, dy)
        
        # 적 업데이트
        for enemy in self.enemy_list:
            if enemy.is_alive:
                enemy.update()
        
        # 전투 처리
        self._handle_combat()
        
        # 죽은 적 제거 및 새 적 생성
        self._cleanup_and_respawn_enemies()
        
        # 게임 오버 체크
        if not self.player.is_alive:
            self.game_over = True
    
    def _handle_combat(self):
        """전투 로직을 처리합니다"""
        # 플레이어 공격 체크 (자동 공격 - 근처 적에게)
        if self.player.can_attack():
            for enemy in self.enemy_list:
                if not enemy.is_alive:
                    continue
                
                # 공격 범위 내에 있는지 확인
                attack_range_x, attack_range_y, attack_range_radius = self.player.get_attack_hitbox()
                if enemy.is_in_range(attack_range_x, attack_range_y, attack_range_radius):
                    if self.player.attack():
                        enemy.take_damage(self.player.attack_damage)
                        
                        # 적이 죽으면 경험치와 아이템 드롭
                        if not enemy.is_alive:
                            self.player.gain_xp(enemy.xp_reward)
                            # 아이템 드롭 (랜덤)
                            if random.random() < 0.3:  # 30% 확률
                                item_type = random.choice(["힐 포션", "마나 포션", "골드"])
                                self.inventory.add_item(item_type, 1)
                        break
        
        # 적 공격은 Enemy 클래스에서 자동으로 처리됨
    
    def _cleanup_and_respawn_enemies(self):
        """죽은 적을 제거하고 필요시 새 적을 생성합니다"""
        # 죽은 적 개수 세기
        dead_count = sum(1 for enemy in self.enemy_list if not enemy.is_alive)
        alive_count = len(self.enemy_list) - dead_count
        
        # 살아있는 적이 3명 미만이면 새로 생성
        if alive_count < 3:
            num_to_spawn = 3 - alive_count
            for _ in range(num_to_spawn):
                # 화면 가장자리에서 스폰
                side = random.randint(0, 3)
                if side == 0:  # 위
                    x = random.randint(0, SCREEN_WIDTH)
                    y = SCREEN_HEIGHT
                elif side == 1:  # 오른쪽
                    x = SCREEN_WIDTH
                    y = random.randint(0, SCREEN_HEIGHT)
                elif side == 2:  # 아래
                    x = random.randint(0, SCREEN_WIDTH)
                    y = 0
                else:  # 왼쪽
                    x = 0
                    y = random.randint(0, SCREEN_HEIGHT)
                
                enemy_type = random.choice(["basic", "basic", "basic", "strong"])
                enemy = Enemy(x, y, enemy_type)
                enemy.set_target(self.player)
                self.enemy_list.append(enemy)
    
    def on_key_press(self, key, modifiers):
        """키보드 키가 눌렸을 때"""
        # 이동 키
        if key == arcade.key.LEFT or key == arcade.key.A:
            self.key_left = True
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.key_right = True
        elif key == arcade.key.UP or key == arcade.key.W:
            self.key_up = True
        elif key == arcade.key.DOWN or key == arcade.key.S:
            self.key_down = True
        
        # 공격
        elif key == arcade.key.SPACE:
            if self.player.attack():
                # 근처 적 찾아서 공격
                for enemy in self.enemy_list:
                    if not enemy.is_alive:
                        continue
                    attack_range_x, attack_range_y, attack_range_radius = self.player.get_attack_hitbox()
                    if enemy.is_in_range(attack_range_x, attack_range_y, attack_range_radius):
                        enemy.take_damage(self.player.attack_damage)
                        if not enemy.is_alive:
                            self.player.gain_xp(enemy.xp_reward)
                            if random.random() < 0.3:
                                self.inventory.add_item(random.choice(["힐 포션", "마나 포션", "골드"]), 1)
                        break
        
        # 인벤토리 토글
        elif key == arcade.key.I:
            self.ui.show_inventory = not self.ui.show_inventory
        
        # 게임 재시작
        elif key == arcade.key.R and self.game_over:
            self._restart_game()
    
    def on_key_release(self, key, modifiers):
        """키보드 키가 떼어졌을 때"""
        if key == arcade.key.LEFT or key == arcade.key.A:
            self.key_left = False
        elif key == arcade.key.RIGHT or key == arcade.key.D:
            self.key_right = False
        elif key == arcade.key.UP or key == arcade.key.W:
            self.key_up = False
        elif key == arcade.key.DOWN or key == arcade.key.S:
            self.key_down = False
    
    def on_mouse_press(self, x, y, button, modifiers):
        """마우스가 눌렸을 때 (PC용 또는 모바일 터치)"""
        if button == arcade.MOUSE_BUTTON_LEFT:
            # 모바일 버튼 체크
            attack_bounds = self.ui.get_mobile_attack_button_bounds()
            if attack_bounds:
                ax, ay, radius = attack_bounds
                distance = math.sqrt((x - ax)**2 + (y - ay)**2)
                if distance <= radius:
                    # 공격 버튼
                    if self.player.attack():
                        for enemy in self.enemy_list:
                            if not enemy.is_alive:
                                continue
                            attack_range_x, attack_range_y, attack_range_radius = self.player.get_attack_hitbox()
                            if enemy.is_in_range(attack_range_x, attack_range_y, attack_range_radius):
                                enemy.take_damage(self.player.attack_damage)
                                if not enemy.is_alive:
                                    self.player.gain_xp(enemy.xp_reward)
                                    if random.random() < 0.3:
                                        self.inventory.add_item(random.choice(["힐 포션", "마나 포션", "골드"]), 1)
                                break
                    return
            
            inv_bounds = self.ui.get_mobile_inventory_button_bounds()
            if inv_bounds:
                ax, ay, radius = inv_bounds
                distance = math.sqrt((x - ax)**2 + (y - ay)**2)
                if distance <= radius:
                    # 인벤토리 버튼
                    self.ui.show_inventory = not self.ui.show_inventory
                    return
            
            # 터치 이동 시작
            self.touch_start_pos = (x, y)
            self.touch_current_pos = (x, y)
    
    def on_mouse_drag(self, x, y, dx, dy, buttons, modifiers):
        """마우스 드래그 (터치 이동)"""
        if buttons == arcade.MOUSE_BUTTON_LEFT:
            self.touch_current_pos = (x, y)
    
    def on_mouse_release(self, x, y, button, modifiers):
        """마우스가 떼어졌을 때"""
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.touch_start_pos = None
            self.touch_current_pos = None
    
    def on_resize(self, width, height):
        """윈도우 크기 변경 시"""
        super().on_resize(width, height)
        self.ui.update_window_size(width, height)
    
    def _restart_game(self):
        """게임을 재시작합니다"""
        # 모든 상태 초기화
        self.game_over = False
        
        # 플레이어 재생성
        self.player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.player_sprite_list = arcade.SpriteList()
        self.player_sprite_list.append(self.player)
        
        # 적 재생성
        self.enemy_list = arcade.SpriteList()
        self._spawn_initial_enemies()
        
        # 인벤토리 초기화
        self.inventory = Inventory()
        
        # 입력 상태 초기화
        self.key_left = False
        self.key_right = False
        self.key_up = False
        self.key_down = False
        self.touch_start_pos = None
        self.touch_current_pos = None

