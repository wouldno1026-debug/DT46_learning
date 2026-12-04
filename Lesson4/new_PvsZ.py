from abc import ABC, abstractmethod

class Plant(ABC):

    name: str = "基础植物"
    cost: int = 0
    cooldown: float = 0.0
    plantable_on: tuple = ("草地",)
    
    def __init__(self, hp: int):
        self.max_hp = hp
        self.hp = hp

    @property
    def is_alive(self) -> bool:
        """判断植物是否存活。用法: if plant.is_alive:"""
        return self.hp > 0

    def take_damage(self, damage: int) -> None:
        """所有植物通用的扣血逻辑"""
        if not self.is_alive:
            return  
        
        self.hp -= damage
        
        if self.hp <= 0:
            self.hp = 0
            self.die()

    def die(self) -> None:
        print(f"💀 [系统提示] 你的 {self.name} 已阵亡。")

    @abstractmethod
    def action(self) -> None:
        """植物每回合的行动逻辑，子类必须实现"""
        pass

    # 魔术方法：定义对象的字符串表现形式，方便调试
    def __str__(self) -> str:
        return f"<{self.name}: {self.hp}/{self.max_hp} HP>"

class Sunflower(Plant):
    name = "向日葵"
    cost = 50
    cooldown = 7.5
    plantable_on = ("草地", "睡莲", "花盆")
    sunlight_amount = 25

    def __init__(self):
        super().__init__(hp=300)

    def action(self):
        if not self.is_alive:
            return "向日葵已阵亡，无法产出阳光。"
        
        return f"🌻 {self.name} 产生了 {self.sunlight_amount} 点阳光！"

class WallNut(Plant):

    name = "坚果"
    cost = 50
    cooldown = 30.0
    plantable_on = ("草地", "睡莲", "花盆")

    def __init__(self):
        super().__init__(hp=4000)

    @property
    def damage_level(self):
        if not self.is_alive:
            return "已阵亡"
        
        hp_ratio = self.hp / self.max_hp
        
        if hp_ratio > 2 / 3:
            return "完好"
        elif hp_ratio > 1 / 3:
            return "轻度受损"
        else:
            return "严重受损"

    def action(self):
        if not self.is_alive:
            return "坚果已阵亡。"
        
        return f"🥜 {self.name} 当前状态：{self.damage_level} (剩余耐久 {self.hp})"

# 普通豌豆射手
class Peashooter(Plant):
    name = "豌豆射手"
    cost = 100
    cooldown = 7.5
    plantable_on = ("草地", "睡莲", "花盆")
    
    # 核心配置：把射击的细节抽离成属性
    shoot_count = 1             # 每次射几发
    bullet_damage = 20          # 单发伤害
    bullet_type = "普通豌豆"     # 子弹类型

    def __init__(self):
        super().__init__(hp=300)

    def action(self) -> str:
        if not self.is_alive:
            return f"❌ {self.name} 已阵亡，无法攻击。"

        attack_logs = []
        for _ in range(self.shoot_count):
            attack_logs.append(f"发射了{self.bullet_type}，造成 {self.bullet_damage} 点伤害")
            
        return f"🌱 {self.name}: " + "，".join(attack_logs) + "！"


# 2. 双发射手
class Repeater(Peashooter):
    name = "双发射手"
    cost = 200
    
    shoot_count = 2  


# 3. 寒冰射手
class SnowPea(Peashooter):
    name = "寒冰射手"
    cost = 175
    bullet_type = "寒冰豌豆"

    def __init__(self):
        super().__init__()

    def action(self) -> str:
        #把父类返回的字符串拿过来（复用代码）
        base_action = super().action()
        
        if not self.is_alive:
            return base_action
            
        return f"❄️ {base_action}，并附带了【减速】效果！"

if __name__ == "__main__":
    # 1. 玩家种下了一堆植物
    sunflower = Sunflower()
    wallnut = WallNut()
    peashooter = Peashooter()
    repeater = Repeater()
    snowpea = SnowPea()

    # 2. 核心操作：把它们全都塞进一个列表里！
    # 注意：这个列表里没有任何类型限制，只要它们都是 Plant 就行
    plants = [sunflower, wallnut, peashooter, repeater, snowpea]

    print("--- 僵尸来了，所有植物准备行动！ ---")
    
    # 3. 这就是多态！
    # 循环里的 plant 变量，指向的其实是不同的子类对象。
    # 但我们不需要写 if type == Sunflower, elif type == WallNut...
    # 我们统一调用 plant.action()，Python 会自动根据对象的真实类型去执行对应的方法！
    for plant in plants:
        print(plant.action())

    print("\n--- 僵尸开始啃咬，所有植物受到伤害！ ---")
    
    # 同样，多态也体现在这里：统一调用 take_damage
    for plant in plants:
        plant.take_damage(150)  # 每个植物扣 150 血
        
    print("\n--- 再次查看所有植物状态 ---")
    for plant in plants:
        # 统一打印，自动调用父类的 __str__ 魔术方法，展示当前血量
        print(plant) 