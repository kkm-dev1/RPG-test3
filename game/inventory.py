"""
인벤토리 시스템
아이템을 관리하는 클래스입니다.
"""
from typing import List, Dict


class Inventory:
    """인벤토리 관리 클래스"""
    
    def __init__(self, max_size=20):
        self.max_size = max_size
        self.items: List[Dict] = []  # [{"name": str, "count": int, "type": str}]
    
    def add_item(self, item_name: str, count: int = 1, item_type: str = "consumable"):
        """아이템을 추가합니다"""
        # 기존 아이템이 있으면 개수만 증가
        for item in self.items:
            if item["name"] == item_name:
                item["count"] += count
                return True
        
        # 새 아이템 추가 (공간 체크)
        if len(self.items) >= self.max_size:
            return False  # 인벤토리 가득 참
        
        self.items.append({
            "name": item_name,
            "count": count,
            "type": item_type
        })
        return True
    
    def remove_item(self, item_name: str, count: int = 1):
        """아이템을 제거합니다"""
        for item in self.items:
            if item["name"] == item_name:
                item["count"] -= count
                if item["count"] <= 0:
                    self.items.remove(item)
                return True
        return False
    
    def has_item(self, item_name: str, count: int = 1) -> bool:
        """아이템이 있는지 확인합니다"""
        for item in self.items:
            if item["name"] == item_name and item["count"] >= count:
                return True
        return False
    
    def get_item_count(self, item_name: str) -> int:
        """아이템 개수를 반환합니다"""
        for item in self.items:
            if item["name"] == item_name:
                return item["count"]
        return 0

