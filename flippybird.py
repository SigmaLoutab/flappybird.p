from asyncio import current_task

from gevent.libuv.watcher import libuv_error_wrapper
from pygame  import*
from random import randint
init()
window_size = 1200, 800
window = display.set_mode(window_size)
clock = time.Clock()

player_rect = Rect(150, window_size[1] // 2 - 100, 100, 100)
def generate_pipes(count, start_x, pipe_width=140, gap=280, min_height=50, max_height=440, distance=650):
    pipes = []
    current_x = start_x
    for i in range(count):
        height = randint(min_height, max_height)
        top_pipe = Rect(current_x, 0, pipe_width, height)
        bottom_pipe = Rect(current_x, height + gap, pipe_width, window_size[1] - (height +gap))
        pipes.extend([top_pipe, bottom_pipe])
        current_x += distance

    return pipes
pies = generate_pipes(150, window_size[0])

main_font = font.Font(None, 100)
game_over_font = font.Font(None, 80)

score = 0
lose = False
y_vel = 2

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()
            exit()

        window.fill("sky blue")
        draw.rect(window, "red", player_rect)
        for pie in pies[:]:
            if not lose:
                pie.x -= 10
            draw.rect(window, "green", pie)
            if pie.x <= -140:
                pies.remove(pie)
                score += 0.5
            if player_rect.colliderect(pie):
                los= True
            if len(pies) < 0:
                last_pipe_x = pies[-1].x if pies else window_size[0]
                pies += generate_pipes(10, last_pipe_x + 650)

            score_text = main_font.render(f"{int(score)}", 1 ,"black")
            window.blit(score_text, (window_size[0] // 2 - score_text.get_width() // 2, 40))
            if player_rect.y >= window_size[1] - player_rect.h:
                lose = True

            if lose:
                player_rect.y += y_veL
                y_vel += 1.1
                lose_text = game_over_font.render("Game Over! Press R", True, "red")
                text_rect = lose_text.get_rect(center=(window_size[0] // 2, window_size[1] // 2))
                window.blit(lose_text, text_rect)

            display.update()
            clock.tick(60)
            keys = key.get_pressed()
            if not lose:
                if keys[K_w]: player_rect.y -= 15
                if keys[K_s]: player_rect.y += 15
            if keys[K_n] and lose:
                lose = False
                score = 0
                player_rect.y = window_size[1] // 2 - 100
                y_vel = 2
                pies = generate_pipes(150, window_size[0])
