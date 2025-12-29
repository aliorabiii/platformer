import pgzrun
import math
import random

#constants
WIDTH = 800
HEIGHT = 600
GRAVITY = 0.8
JUMP_STRENGTH = -15


game_state = "menu"  
music_on = True
sounds_on = True
score = 0
coins_collected = 0
total_coins = 5


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 48
        self.vel_x = 0
        self.vel_y = 0
        self.speed = 4
        self.on_ground = False
        self.facing_right = True
        
        # Animation
        self.frame = 0
        self.animation_timer = 0
        self.animation_speed = 0.15
        self.state = "idle"  # idle, walk, jump
        
    def update(self):
        # Handle input
        if keyboard.left:
            self.vel_x = -self.speed
            self.facing_right = False
            if self.on_ground:
                self.state = "walk"
        elif keyboard.right:
            self.vel_x = self.speed
            self.facing_right = True
            if self.on_ground:
                self.state = "walk"
        else:
            self.vel_x = 0
            if self.on_ground:
                self.state = "idle"
        
        if keyboard.space and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False
            self.state = "jump"
            if sounds_on:
                sounds.jump.play()
        

        self.vel_y += GRAVITY
        
        # Update position
        self.x += self.vel_x
        self.y += self.vel_y
        

        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.width:
            self.x = WIDTH - self.width
        

        if self.y > HEIGHT:
            global game_state
            game_state = "lost"
        
        # Update animation
        self.animation_timer += self.animation_speed
        if self.animation_timer >= 1:
            self.animation_timer = 0
            self.frame = (self.frame + 1) % 4
    
    def draw(self):
        # Simple sprite animation using colored rectangles with patterns
        color = "blue"
        if self.state == "walk":
            # Walking animation - leg movement
            offset = math.sin(self.frame * math.pi / 2) * 3
            screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height - 10), color)
            # Legs
            screen.draw.filled_rect(Rect(self.x + 5, self.y + self.height - 10, 8, 10 + offset), "darkblue")
            screen.draw.filled_rect(Rect(self.x + 19, self.y + self.height - 10, 8, 10 - offset), "darkblue")
        elif self.state == "idle":
            # Idle animation - breathing
            breathe = math.sin(self.frame * math.pi / 2) * 2
            screen.draw.filled_rect(Rect(self.x, self.y + breathe, self.width, self.height - breathe), color)
            # Legs
            screen.draw.filled_rect(Rect(self.x + 5, self.y + self.height, 8, 10), "darkblue")
            screen.draw.filled_rect(Rect(self.x + 19, self.y + self.height, 8, 10), "darkblue")
        else:
            # Jump
            screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height - 5), color)
            screen.draw.filled_rect(Rect(self.x + 8, self.y + self.height - 5, 6, 8), "darkblue")
            screen.draw.filled_rect(Rect(self.x + 18, self.y + self.height - 5, 6, 8), "darkblue")
        
        # Face direction indicator
        eye_x = self.x + (22 if self.facing_right else 10)
        screen.draw.filled_circle((eye_x, self.y + 15), 3, "white")

# Enemy classes
class FlyingEnemy:
    def __init__(self, x, y, area_left, area_right):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 30
        self.area_left = area_left
        self.area_right = area_right
        self.speed = 2
        self.direction = 1
        self.frame = 0
        self.animation_timer = 0
        
    def update(self):
        # Move in area
        self.x += self.speed * self.direction
        
        if self.x <= self.area_left or self.x >= self.area_right:
            self.direction *= -1
        
        # Idle animation
        self.animation_timer += 0.1
        if self.animation_timer >= 1:
            self.animation_timer = 0
            self.frame = (self.frame + 1) % 4
    
    def draw(self):
        # Flying enemy with wing animation
        wing_flap = math.sin(self.frame * math.pi / 2) * 5
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height), "red")
        # Wings
        screen.draw.filled_rect(Rect(self.x - 5, self.y + 10 + wing_flap, 8, 4), "darkred")
        screen.draw.filled_rect(Rect(self.x + self.width - 3, self.y + 10 + wing_flap, 8, 4), "darkred")
        # Eyes
        screen.draw.filled_circle((self.x + 8, self.y + 12), 3, "yellow")
        screen.draw.filled_circle((self.x + 22, self.y + 12), 3, "yellow")

class GroundEnemy:
    def __init__(self, x, y, area_left, area_right):
        self.x = x
        self.y = y
        self.width = 35
        self.height = 35
        self.area_left = area_left
        self.area_right = area_right
        self.speed = 1.5
        self.direction = 1
        self.frame = 0
        self.animation_timer = 0
    
    def update(self):
        # Move in area
        self.x += self.speed * self.direction
        
        if self.x <= self.area_left or self.x >= self.area_right:
            self.direction *= -1
        
        # Walking animation
        self.animation_timer += 0.12
        if self.animation_timer >= 1:
            self.animation_timer = 0
            self.frame = (self.frame + 1) % 4
    
    def draw(self):
        # Ground enemy with leg movement
        leg_move = math.sin(self.frame * math.pi / 2) * 4
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height - 8), "purple")
        # Legs with animation
        screen.draw.filled_rect(Rect(self.x + 5, self.y + self.height - 8, 6, 8 + leg_move), "darkviolet")
        screen.draw.filled_rect(Rect(self.x + 24, self.y + self.height - 8, 6, 8 - leg_move), "darkviolet")
        # Eyes (looking around - idle animation)
        look = math.sin(self.frame * math.pi / 4) * 2
        screen.draw.filled_circle((self.x + 10 + look, self.y + 12), 3, "yellow")
        screen.draw.filled_circle((self.x + 25 + look, self.y + 12), 3, "yellow")

# Platform class
class Platform:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    
    def draw(self):
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height), "green")
        screen.draw.rect(Rect(self.x, self.y, self.width, self.height), "darkgreen")

# Coin class
class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 12
        self.collected = False
        self.frame = 0
        
    def update(self):
        self.frame += 0.1
    
    def draw(self):
        if not self.collected:
            # Spinning coin animation
            scale = abs(math.sin(self.frame))
            screen.draw.filled_circle((self.x, self.y), self.radius * scale, "gold")
            screen.draw.circle((self.x, self.y), self.radius * scale, "orange")

# Initialize game objects
player = Player(50, 400)

platforms = [
    Platform(0, 550, 300, 50),
    Platform(350, 450, 200, 50),
    Platform(600, 350, 200, 50),
    Platform(200, 300, 150, 50),
    Platform(450, 200, 200, 50),
]

enemies = [
    FlyingEnemy(400, 250, 350, 550),
    GroundEnemy(220, 515, 0, 300),
]

coins = [
    Coin(150, 500),
    Coin(450, 400),
    Coin(700, 300),
    Coin(300, 250),
    Coin(550, 150),
]

# Menu buttons
play_button = Rect(300, 250, 200, 50)
sound_button = Rect(300, 320, 200, 50)
exit_button = Rect(300, 390, 200, 50)

def reset_game():
    global player, coins_collected, score, game_state, enemies, coins
    player = Player(50, 400)
    coins_collected = 0
    score = 0
    game_state = "playing"
    
    enemies = [
        FlyingEnemy(400, 250, 350, 550),
        GroundEnemy(220, 515, 0, 300),
    ]
    
    coins = [
        Coin(150, 500),
        Coin(450, 400),
        Coin(700, 300),
        Coin(300, 250),
        Coin(550, 150),
    ]

def update():
    global game_state, coins_collected, music_on, sounds_on
    
    if game_state == "playing":
        player.update()
        
        # Platform collision
        player.on_ground = False
        for platform in platforms:
            if (player.x + player.width > platform.x and 
                player.x < platform.x + platform.width and
                player.y + player.height > platform.y and
                player.y + player.height < platform.y + 20 and
                player.vel_y >= 0):
                player.y = platform.y - player.height
                player.vel_y = 0
                player.on_ground = True
        
        # Enemy collision
        for enemy in enemies:
            enemy.update()
            if (player.x + player.width > enemy.x and 
                player.x < enemy.x + enemy.width and
                player.y + player.height > enemy.y and
                player.y < enemy.y + enemy.height):
                game_state = "lost"
                if sounds_on:
                    sounds.hit.play()
        
        # Coin collection
        for coin in coins:
            coin.update()
            if not coin.collected:
                dist = math.sqrt((player.x + player.width/2 - coin.x)**2 + 
                               (player.y + player.height/2 - coin.y)**2)
                if dist < player.width/2 + coin.radius:
                    coin.collected = True
                    coins_collected += 1
                    if sounds_on:
                        sounds.coin.play()
                    
                    if coins_collected >= total_coins:
                        game_state = "won"

def draw():
    screen.fill("lightblue")
    
    if game_state == "menu":
        screen.draw.text("PLATFORMER GAME", center=(400, 150), fontsize=60, color="darkblue")
        
        screen.draw.filled_rect(play_button, "green")
        screen.draw.text("PLAY", center=play_button.center, fontsize=40, color="white")
        
        sound_text = "SOUND: ON" if sounds_on else "SOUND: OFF"
        screen.draw.filled_rect(sound_button, "blue")
        screen.draw.text(sound_text, center=sound_button.center, fontsize=35, color="white")
        
        screen.draw.filled_rect(exit_button, "red")
        screen.draw.text("EXIT", center=exit_button.center, fontsize=40, color="white")
        
    elif game_state == "playing":
        # Draw platforms
        for platform in platforms:
            platform.draw()
        
        # Draw coins
        for coin in coins:
            coin.draw()
        
        # Draw enemies
        for enemy in enemies:
            enemy.draw()
        
        # Draw player
        player.draw()
        
        # Draw UI
        screen.draw.text(f"Coins: {coins_collected}/{total_coins}", (10, 10), fontsize=30, color="black")
        
    elif game_state == "won":
        screen.fill("gold")
        screen.draw.text("YOU WIN!", center=(400, 250), fontsize=80, color="green")
        screen.draw.text("Press ENTER to return to menu", center=(400, 350), fontsize=40, color="darkgreen")
        
    elif game_state == "lost":
        screen.fill("darkred")
        screen.draw.text("GAME OVER!", center=(400, 250), fontsize=80, color="red")
        screen.draw.text("Press ENTER to return to menu", center=(400, 350), fontsize=40, color="white")

def on_mouse_down(pos):
    global game_state, sounds_on
    
    if game_state == "menu":
        if play_button.collidepoint(pos):
            reset_game()
            if sounds_on:
                sounds.click.play()
        elif sound_button.collidepoint(pos):
            sounds_on = not sounds_on
            if sounds_on:
                sounds.click.play()
        elif exit_button.collidepoint(pos):
            exit()

def on_key_down(key):
    global game_state
    if key == keys.RETURN and game_state in ["won", "lost"]:
        game_state = "menu"

pgzrun.go()
