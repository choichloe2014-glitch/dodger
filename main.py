"""
The final version of the Dodger game
"""

import pygame, random, sys
from pygame.locals import *
from pathlib import Path

# 파일을 불러오는 코드
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / 'assets'
player_image = pygame.image.load(str(ASSETS_DIR / "player.png"))
baddie_image = pygame.image.load(str(ASSETS_DIR / "baddie.png"))


WINDOWWIDTH = 600
WINDOWHEIGHT = 600
TEXTCOLOR = (0, 0, 0)
BACKGROUNDCOLOR = (255, 255, 255)
FPS = 60
BADDIEMINSIZE = 10
BADDIEMAXSIZE = 40
BADDIEMINSPEED = 1
BADDIEMAXSPEED = 8
ADDNEWBADDIERATE = 6
PLAYERMOVERATE = 5

#프로그램을 종료하는 함수
def terminate():
    pygame.quit()
    sys.exit()

# 텍스트를 화면에 보여주는 함수
def draw_text(text, font, surface, x, y):
    textobj = font.render(text, 1, TEXTCOLOR)
    textrect = textobj.get_rect()
    textrect.topleft = (x, y)
    surface.blit(textobj, textrect)

# 게임 시작 전에 사용자가 "키를 누르기"를 기다리는 함수
def wait_For_Player_To_Press_Key():
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                terminate()
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:  #
                    terminate()
                return

# 플레이어와 baddie가 충돌했는지 확인하는 함수
def player_has_hit_baddie(player_rect, baddies):
    for b in baddies:# baddie 중에 하나라도 충돌했을 때
        if player_rect.colliderect(b['rect']):
            return True
        return False

# Set up pygame, the window, and the mouse cursor.
pygame.init()
main_clock = pygame.time.Clock()
window_surface = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
pygame.display.set_caption('Dodger')
pygame.mouse.set_visible(False)

font = pygame.font.SysFont(None, 48)

# 게임 사운드를 불러온다.
game_over_sound = pygame.mixer.Sound(str(ASSETS_DIR /'gameover.wav'))
pygame.mixer.music.load(str(ASSETS_DIR /'background.mid'))

# 이미지는 화면에 그림을 그리기 위한 그림정보
# Rect는 이미지의 위치, 이동, 충돌을 관리하기 위한 네모 영역
# 프로그램에서는 이미지를 직접 쓰지 않고 Rect로 움직임과 충돌을 처리
player_rect = player_image.get_rect()

# 윈도우 화면을 BACKGROUNDCOLOR로 채움
window_surface.fill(BACKGROUNDCOLOR)
draw_text('Dodger', font, window_surface, (WINDOWWIDTH / 3), (WINDOWHEIGHT / 3))
draw_text('Press a key to start.', font, window_surface, (WINDOWWIDTH / 3) - 30, (WINDOWHEIGHT / 3) + 50)

# 화면을 업데이트
pygame.display.update()

# 대기 함수 호출
wait_For_Player_To_Press_Key()

player_rect.topleft = (WINDOWWIDTH / 2, WINDOWWIDTH - 50)
move_left = move_right = move_up = move_down = False

#적 생성 + 생성 카운터
baddies = []
baddie_add_counter = 0

#최고점
top_score = 0

while True:
    #게임 시작할 때마다 초기화
    baddies = []
    score = 0
    player_rect.topleft = (WINDOWWIDTH / 2, WINDOWHEIGHT - 50)
    move_left = move_right = move_up = move_down = False
    baddie_add_counter = 0

    # background 음악을 재생
    pygame.mixer.music.play(-1,0.0)

    while True:
        # 시간이 지날 때마다 점수가 1 올라감
        score += 1
        for event in pygame.event.get():
            if event.type == QUIT:
                terminate()
            if event.type == KEYDOWN:
                # 왼쪽 화살표 키 또는 a키를 눌렀을 때, 플레이어가 오른쪽으로 가는 값은 False, 플레이어가 왼쪽으로 가는 값은 True.
                if event.key == K_LEFT or event.key == K_a:
                    # 만약에 오른쪽으로 가는 값(move_right)도 True가 된다면, 플레이어가 어느 쪽으로 갈지 판단이 안되기 때문에
                    # 오른쪽으로 가는 값은 False로 설정을 해줌.
                    move_right = False
                    move_left = True
                 # 오른쪽 화살표 키 또는 d키를 눌렀을 때, 플레이어가 왼쪽으로 가는 값은 False, 플레이어가 오른쪽으로 가는 값은 True.
                if event.key == K_RIGHT or event.key == K_d:
                     # 만약에 왼쪽으로 가는 값(move_left)도 True가 된다면, 플레이어가 어느 쪽으로 갈지 판단이 안되기 때문에
                    # 왼쪽으로 가는 값은 False로 설정을 해줌.
                    move_left = False
                    move_right = True
                 # 위쪽 화살표 키 또는 w키를 눌렀을 때, 플레이어가 아래쪽으로 가는 값은 False, 플레이어가 위쪽으로 가는 값은 True.
                if event.key == K_UP or event.key == K_w:
                     # 만약에 아래쪽으로 가는 값(move_down)도 True가 된다면, 플레이어가 어느 쪽으로 갈지 판단이 안되기 때문에
                    # 아래쪽으로 가는 값은 False로 설정을 해줌.
                    move_down = False
                    move_up = True
                 # 아래쪽 화살표 키 또는 s키를 눌렀을 때, 플레이어가 위쪽으로 가는 값은 False, 플레이어가 아래쪽으로 가는 값은 True.
                if event.key == K_DOWN or event.key == K_s:
                     # 만약에 위쪽으로 가는 값(move_up)도 True가 된다면, 플레이어가 어느 쪽으로 갈지 판단이 안되기 때문에
                    # 위쪽으로 가는 값은 False로 설정을 해줌.
                    move_down = True
                    move_up = False
            #키를 눌렀다가 떼었을 때
            if event.type == KEYUP:
                # 눌렀다가 떼었던 키가 왼쪽 화살표키이거나 a키일 때
                if event.key == K_LEFT or event.key == K_a:
                # 왼쪽으로 가는 값을 False 로 바꾸지 않으면 키가 한 번 눌리면 계속 왼쪽으로 가는 값(move_left)이
                # True 가 되기 때문에 왼쪽으로 계속 움직임.
                # 키가 한 번 눌리면 왼쪽으로 한 번만 움직이기 위해서 값(move_left)을 False로 바꿈.
                    move_left = False
                # 눌렀다가 떼었던 키가 오른쪽 화살표키이거나 d키일 때
                if event.key == K_RIGHT or event.key == K_d:
                # 오른쪽으로 가는 값을 False 로 바꾸지 않으면 키가 한 번 눌리면 계속 오른쪽으로 가는 값(move_right)이
                # True 가 되기 때문에 오른쪽으로 계속 움직임.
                # 키가 한 번 눌리면 오른쪽으로 한 번만 움직이기 위해서 값(move_right)을 False로 바꿈.
                    move_right = False
                # 눌렀다가 떼었던 키가 위쪽 화살표키이거나 w키일 때
                if event.key == K_UP or event.key == K_w:
                # 위쪽으로 가는 값을 False 로 바꾸지 않으면 키가 한 번 눌리면 계속 위쪽으로 가는 값(move_up)이
                # True 가 되기 때문에 위쪽으로 계속 움직임.
                # 키가 한 번 눌리면 위쪽으로 한 번만 움직이기 위해서 값(move_up)을 False로 바꿈.
                    move_up = False
                # 눌렀다가 떼었던 키가 아래쪽 화살표키이거나 s키일 때
                if event.key == K_DOWN or event.key == K_s:
                # 아래쪽으로 가는 값을 False 로 바꾸지 않으면 키가 한 번 눌리면 계속 아래쪽으로 가는 값(move_down)이
                # True 가 되기 때문에 아래쪽으로 계속 움직임.
                # 키가 한 번 눌리면 아래쪽으로 한 번만 움직이기 위해서 값(move_down)을 False로 바꿈.
                    move_down = False
                # ESC 키를 눌렀다가 떼면 게임이 종료된다
                if event.key == K_ESCAPE:
                    terminate()
            # 마우스로 플레이어를 움직이게 한다
            if event.type == MOUSEMOTION:
                # 플레이어의 센터포지션이 마우스의 위치(event.pos)로 바뀐다
                player_rect.centerx = event.pos[0]
                player_rect.centery = event.pos[1]

        # 왼쪽으로 이동하는 값이 True이고, 플레이어가 X가 0보다 클 때(화면을 벗어나지 않을 때)
        if move_left and player_rect.left > 0:
            # move_ip는 object를 주어진 x, y 좌표로 이동시킨다
            # 왼쪽 방향으로 PLAYERMOVERATE만큼 플레이어를 이동
            player_rect.move_ip(-1 * PLAYERMOVERATE, 0)

        # 오른쪽으로 움직이는 값이 True이고, 플레이어의 오른쪽 좌표가 윈도우창을 벗어나지 않을 때
        if move_right and player_rect.right < WINDOWWIDTH:
            player_rect.move_ip(PLAYERMOVERATE, 0)
        # 위쪽으로 움직이는 값이 True이고, 플레이어의 위쪽이 0보다 클 때(윈도우창을 벗어나지 않을 때)
        if move_up and player_rect.top > 0:
            player_rect.move_ip(0, -1 * PLAYERMOVERATE)
        # 아래쪽으로 움직이는 값이 True이고, 플레이어의 아래쪽이 윈도우창을 벗어나지 않을 때
        if move_down and player_rect.bottom < WINDOWHEIGHT:
            player_rect.move_ip(0, PLAYERMOVERATE)

        # 적 추가 타이밍
        baddie_add_counter += 1
        if baddie_add_counter == ADDNEWBADDIERATE:
            baddie_add_counter = 0
            # baddie의 크기는 BADDIEMINSIZE사이 BADDIEMAXSIZE 랜덤값이다
            baddie_size = random.randint(BADDIEMINSIZE, BADDIEMAXSIZE)
            new_baddie = {
                # baddie의 값(baddie의 왼쪽, 위쪽, 가로, 높이)을 정해서 네모로 만든다
                'rect': pygame.Rect(
                    random.randint(0, WINDOWWIDTH- baddie_size),
                    0 - baddie_size,
                    baddie_size,
                    baddie_size
                ),
                # baddie의 속도는 최소(BADDIEMINSPEED)와 최대(BADDIEMAXSPEED)사이의 랜덤값
                'speed': random.randint(BADDIEMINSPEED, BADDIEMAXSPEED),
                # baddie를 baddie_image로 baddie_size만큼 scale해서 표면을 바꾼다
                'surface': pygame.transform.scale(baddie_image, (baddie_size, baddie_size))
            }
            # 새로운 baddie를 baddie리스트에 추가한다.
            baddies.append(new_baddie)
        
        # baddie를 주어진 좌표만큼 이동시킴.
        # baddie의 스피드는 랜덤값이여서 baddie들이 움직이는 속도가 다 다름.
        for b in baddies:
            b['rect'].move_ip(0, b['speed'])

        # 화면 아래로 나간 적 삭제
        # baddielist에서 element가 삭제되면 반복이 꼬일 수 있어서 복제본을 사용.
        for b in baddies[:]:
            if b['rect'].top > WINDOWHEIGHT:
                baddies.remove(b)

        window_surface.fill(BACKGROUNDCOLOR)
        # window_surface에 텍스트를 생성하는데 좌표 위치는 10, 0.
        draw_text(f"Score: {score}", font, window_surface, 10, 0)
        draw_text(f"Top Score: {top_score}", font, window_surface, 10, 40)

        window_surface.blit(player_image, player_rect)
        # player_image를 player_rect 위치에 window_surface에 그린다.
        for b in baddies:
        # surface를 rect 위치에 window_surface에 그린다.
            window_surface.blit(b['surface'], b['rect'])
    
        #지금까지 나온 화면에 그린 내용들을 실제 게임창에 업데이트 한다.
        pygame.display.update()

        #플레이어와 baddie가 부딪히면 gameover.
        if player_has_hit_baddie(player_rect, baddies):
            if score > top_score:
                top_score = score
            break

        main_clock.tick(FPS)

    pygame.mixer.music.stop()
    game_over_sound.play()
    
    draw_text('GAME OVER', font, window_surface, (WINDOWWIDTH /3), (WINDOWHEIGHT/3))
    draw_text('Press a key to play again.', font, window_surface, (WINDOWWIDTH / 3) - 80, (WINDOWHEIGHT / 3) + 50)

    pygame.display.update()
    wait_For_Player_To_Press_Key()


