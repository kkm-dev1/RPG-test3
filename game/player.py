"""
플레이어 클래스
RPG 게임의 주인공 캐릭터를 관리합니다.
"""
import arcade
from game.constants import (
    PLAYER_SPEED, PLAYER_START_HP, PLAYER_START_LEVEL,
    PLAYER_START_XP, ATTACK_COOLDOWN, ATTACK_RANGE
)


class Player(arcade.Sprite):
    """플레이어 캐릭터 클래스"""
    
    def __init__(self, center_x, center_y):
        # 간단한 사각형 스프라이트 생성
        super().__init__(None, scale=1.0)
        self.center_x = center_x
        self.center_y = center_y
        
        # 플레이어 스프라이트 생성 (빨간색 사각형)
        texture = arcade.make_soft_square_texture(
            size=50,
            color=arcade.color.BLUE,
            outer_alpha=255
        )
        self.texture = texture
        self.width = 50
        self.height = 50
        
        # RPG 스탯
        self.level = PLAYER_START_LEVEL
        self.max_hp = PLAYER_START_HP
        self.current_hp = self.max_hp
        self.xp = PLAYER_START_XP
        self.xp_to_next_level = 100
        
        # 전투 관련
        self.attack_damage = 20
        self.attack_cooldown = 0.0
        self.attack_range = ATTACK_RANGE
        
        # 이동 관련
        self.change_x = 0
        self.change_y = 0
        self.speed = PLAYER_SPEED
        
        # 상태
        self.is_alive = True
        
    def update(self):
        """플레이어 업데이트"""
        # 공격 쿨다운 감소
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1/60.0  # 60fps 가정
        
        # 이동 제한 (경계 체크)
        self.center_x += self.change_x * self.speed
        self.center_y += self.change_y * self.speed
        
        # 화면 경계 체크 (나중에 맵으로 확장 가능)
        # 현재는 화면 내에서만 이동
        
        # 죽음 체크
        if self.current_hp <= 0:
            self.current_hp = 0
            self.is_alive = False
    
    def take_damage(self, amount):
        """피해를 받습니다"""
        if self.is_alive:
            self.current_hp -= amount
            if self.current_hp <= 0:
                self.current_hp = 0
                self.is_alive = False
    
    def heal(self, amount):
        """체력을 회복합니다"""
        if self.is_alive:
            self.current_hp = min(self.current_hp + amount, self.max_hp)
    
    def gain_xp(self, amount):
        """경험치를 얻습니다"""
        self.xp += amount
        
        # 레벨업 체크
        while self.xp >= self.xp_to_next_level:
            self.level_up()
    
    def level_up(self):
        """레벨업을 수행합니다"""
        self.xp -= self.xp_to_next_level
        self.level += 1
        # 레벨업 시 스탯 증가
        self.max_hp += 20
        self.current_hp = self.max_hp  # 레벨업 시 체력 풀 회복
        self.attack_damage += 5
        # 다음 레벨 필요 경험치 증가 (지수적)
        self.xp_to_next_level = int(100 * (1.5 ** (self.level - 1)))
    
    def can_attack(self):
        """공격 가능한지 확인"""
        return self.attack_cooldown <= 0 and self.is_alive
    
    def attack(self):
        """공격을 수행합니다"""
        if self.can_attack():
            self.attack_cooldown = ATTACK_COOLDOWN
            return True
        return False
    
    def get_attack_hitbox(self):
        """공격 범위를 반환합니다"""
        # 플레이어 앞쪽 범위 (간단하게 원형으로)
        return (self.center_x, self.center_y, self.attack_range)
    
    def set_movement(self, dx, dy):
        """이동 방향을 설정합니다"""
        # 정규화 (대각선 이동 시 속도 조정)
        if dx != 0 and dy != 0:
            dx *= 0.707  # 1/sqrt(2) 대각선 속도 보정
            dy *= 0.707
        self.change_x = dx
        self.change_y = dy

