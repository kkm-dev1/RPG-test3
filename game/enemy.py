"""
적 NPC 클래스
플레이어와 전투하는 적 캐릭터를 관리합니다.
"""
import arcade
import math
from game.constants import (
    ENEMY_SPEED, ENEMY_HP, ENEMY_XP_REWARD, ENEMY_ATTACK_DAMAGE
)


class Enemy(arcade.Sprite):
    """적 캐릭터 클래스"""
    
    def __init__(self, center_x, center_y, enemy_type="basic"):
        super().__init__(None, scale=1.0)
        self.center_x = center_x
        self.center_y = center_y
        
        # 적 타입에 따른 색상 설정
        colors = {
            "basic": arcade.color.RED,
            "strong": arcade.color.DARK_RED,
            "boss": arcade.color.PURPLE
        }
        color = colors.get(enemy_type, arcade.color.RED)
        
        # 적 스프라이트 생성
        texture = arcade.make_soft_square_texture(
            size=45,
            color=color,
            outer_alpha=255
        )
        self.texture = texture
        self.width = 45
        self.height = 45
        
        # 스탯
        self.max_hp = ENEMY_HP
        self.current_hp = self.max_hp
        self.xp_reward = ENEMY_XP_REWARD
        self.attack_damage = ENEMY_ATTACK_DAMAGE
        self.speed = ENEMY_SPEED
        self.enemy_type = enemy_type
        
        # 적 타입에 따른 보정
        if enemy_type == "strong":
            self.max_hp = int(ENEMY_HP * 1.5)
            self.current_hp = self.max_hp
            self.attack_damage = int(ENEMY_ATTACK_DAMAGE * 1.3)
            self.xp_reward = int(ENEMY_XP_REWARD * 1.5)
        elif enemy_type == "boss":
            self.max_hp = ENEMY_HP * 3
            self.current_hp = self.max_hp
            self.attack_damage = ENEMY_ATTACK_DAMAGE * 2
            self.xp_reward = ENEMY_XP_REWARD * 5
        
        # AI 관련
        self.detection_range = 200  # 플레이어 감지 범위
        self.attack_range = 50  # 공격 가능 범위
        self.attack_cooldown = 0.0
        self.attack_cooldown_max = 1.0
        
        # 상태
        self.is_alive = True
        self.target = None  # 추적 대상 (플레이어)
        
    def update(self):
        """적 업데이트"""
        # 공격 쿨다운 감소
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1/60.0
        
        if not self.is_alive:
            return
        
        # 타겟이 있으면 추적
        if self.target and self.target.is_alive:
            self._follow_target()
        else:
            # 타겟이 없으면 랜덤 이동 또는 정지
            self.change_x = 0
            self.change_y = 0
    
    def _follow_target(self):
        """타겟을 추적합니다"""
        if not self.target:
            return
        
        # 거리 계산
        dx = self.target.center_x - self.center_x
        dy = self.target.center_y - self.center_y
        distance = math.sqrt(dx * dx + dy * dy)
        
        # 감지 범위 내에 있으면 추적
        if distance <= self.detection_range and distance > self.attack_range:
            # 방향 정규화
            if distance > 0:
                dx = dx / distance
                dy = dy / distance
                self.change_x = dx * self.speed
                self.change_y = dy * self.speed
        elif distance <= self.attack_range:
            # 공격 범위 내에 있으면 공격 시도
            self.change_x = 0
            self.change_y = 0
            if self.can_attack():
                self.attack(self.target)
        else:
            # 범위 밖이면 정지
            self.change_x = 0
            self.change_y = 0
        
        # 위치 업데이트
        self.center_x += self.change_x
        self.center_y += self.change_y
    
    def take_damage(self, amount):
        """피해를 받습니다"""
        if self.is_alive:
            self.current_hp -= amount
            if self.current_hp <= 0:
                self.current_hp = 0
                self.is_alive = False
                return True  # 죽었음을 반환
        return False
    
    def can_attack(self):
        """공격 가능한지 확인"""
        return self.attack_cooldown <= 0 and self.is_alive
    
    def attack(self, target):
        """타겟을 공격합니다"""
        if self.can_attack() and target.is_alive:
            self.attack_cooldown = self.attack_cooldown_max
            target.take_damage(self.attack_damage)
            return True
        return False
    
    def set_target(self, target):
        """추적 대상을 설정합니다"""
        self.target = target
    
    def is_in_range(self, x, y, range_distance):
        """특정 위치가 범위 내에 있는지 확인"""
        dx = x - self.center_x
        dy = y - self.center_y
        distance = math.sqrt(dx * dx + dy * dy)
        return distance <= range_distance

