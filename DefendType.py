from Defender import *

class DefKing(Defender):
    def __init__(self, pos, bullet_folder, bullet_size=(40, 40)):
        super().__init__(
            hp=3000,
            damage=120,
            atk_interval=2800, 
            pos=pos,
            bullet_folder=bullet_folder,
            bullet_size=bullet_size
        )


class DefEvil(Defender):
    def __init__(self, pos, bullet_folder, bullet_size=(40, 40)):
        super().__init__(
            hp=2000,
            damage=70,
            atk_interval=1800,
            pos=pos,
            bullet_folder=bullet_folder,
            bullet_size=bullet_size
        )


class DefNor(Defender):
    def __init__(self, pos, bullet_folder, bullet_size=(40, 40)):
        super().__init__(
            hp=1000,
            damage=35,
            atk_interval=1000,
            pos=pos,
            bullet_folder=bullet_folder,
            bullet_size=bullet_size
        )
