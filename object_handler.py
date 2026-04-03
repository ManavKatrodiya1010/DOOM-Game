from npc import *
from random import choices, randrange

class ObjectHandler:
    def __init__(self, game):
        self.game = game
        self.sprite_list = []
        self.npc_list = []
        self.npc_path = 'resources/sprites/npc/'
        self.static_sprite_path = 'resources/sprites/static_sprites/'
        self.animated_sprite_path = 'resources/sprites/animated_sprites/'
        add_sprite = self.add_sprite
        self.npc_positions = {}

        # spawn npc
        self.enemies = 10  # npc count
        self.npc_types = [SoldierNPC, CacoDemonNPC, CyberDemonNPC]
        self.weights = [70, 20, 10]
        self.restricted_area = {(i, j) for i in range(10) for j in range(10)}
        self.spawn_npc()

        # sprite map
        add_sprite(SpriteObject(game))
        add_sprite(AnimatedSprite(game))

        # Green light sprite positions
        green_light_sprite_positions = [
            (1.25, 1.25), (2.5,12.5),  (5.5, 3.25),  (7.5, 2.5),  (18.5, 1.5),
            (1.5, 7.5),   (2.5,20.5),  (5.5, 4.75),  (7.5, 5.5),  (18.5, 7.5),
            (1.5, 13.5),               (5.5,39.25),               (18.5, 12.5),
            (1.5, 19.5),               (5.5,40.75),               (18.5,20.5),
            (1.5, 24.5),                                          (18.5,24.5),
            (1.5, 31.5),                                          (18.5,31.5),
            (1.5, 35.5),                                          (18.5,35.5),
            (1.5, 43.5),                                          (18.5,43.5)
        ]

        # Red light sprite positions
        red_light_sprite_positions = [
            (3.5, 14.5),  (6.5,20.5),   (9.5, 7.5),  (10.5, 20.5),  (12.5, 7.5),  (16.5,37.5),
            (3.5, 18.5),  (6.5,24.5),   (9.5, 12.5),                (12.5, 12.5), (16.5,41.5),
            (3.5,20.5),                 (9.5, 20.5),                (12.5, 31.5),
            (3.5,24.5),                 (9.5, 31.5),                (12.5, 35.5),
                                        (9.5, 35.5)
        ]

        # Add green light animated sprites (green)
        for pos in green_light_sprite_positions:
            add_sprite(AnimatedSprite(game, pos=pos))
        for (x,y) in green_light_sprite_positions:
            add_sprite(AnimatedSprite(game, pos=(x+23, y)))

        # Add red light animated sprites
        for pos in red_light_sprite_positions:
            add_sprite(AnimatedSprite(game, path=self.animated_sprite_path + 'red_light/0.png', pos=pos))
        for (x,y) in red_light_sprite_positions:
            add_sprite(AnimatedSprite(game, path=self.animated_sprite_path + 'red_light/0.png', pos=(x+23, y)))

    def spawn_npc(self):
        for i in range(self.enemies):
            npc = choices(self.npc_types, self.weights)[0]
            pos = x, y = randrange(self.game.map.cols), randrange(self.game.map.rows)
            while (pos in self.game.map.world_map) or (pos in self.restricted_area):
                pos = x, y = randrange(self.game.map.cols), randrange(self.game.map.rows)
            self.add_npc(npc(self.game, pos=(x + 0.5, y + 0.5)))

    def check_win(self):
        if not len(self.npc_positions):
            self.game.object_renderer.win()
            pg.display.flip()
            pg.time.delay(1500)
            self.game.new_game()

    def update(self):
        self.npc_positions = {npc.map_pos for npc in self.npc_list if npc.alive}
        [sprite.update() for sprite in self.sprite_list]
        [npc.update() for npc in self.npc_list]
        self.check_win()

    def add_npc(self, npc):
        self.npc_list.append(npc)

    def add_sprite(self, sprite):
        self.sprite_list.append(sprite)