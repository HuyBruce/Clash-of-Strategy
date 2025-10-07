from Defender import *

class DefKing(Defender):
    def __init__(self, pos, bullet_folder, bullet_size=(40, 40)):
        super().__init__(
            hp=10000,
            damage=300,
            atk_interval=1000,  # 1 giây giữa mỗi lần bắn
            pos=pos,
            bullet_folder=bullet_folder,
            bullet_size=bullet_size
        )


class DefEvil(Defender):
    def __init__(self, pos, bullet_folder, bullet_size=(40, 40)):
        super().__init__(
            hp=5000,
            damage=200,
            atk_interval=1200,
            pos=pos,
            bullet_folder=bullet_folder,
            bullet_size=bullet_size
        )


class DefNor(Defender):
    def __init__(self, pos, bullet_folder, bullet_size=(40, 40)):
        super().__init__(
            hp=3000,
            damage=100,
            atk_interval=800,
            pos=pos,
            bullet_folder=bullet_folder,
            bullet_size=bullet_size
        )
