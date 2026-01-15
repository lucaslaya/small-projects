import argparse
import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
import pygame
import random

parser = argparse.ArgumentParser()
parser.add_argument('agents', help='Number of agents randomly walking, default=4', nargs='?', default=4)
parser.add_argument('-fps', help='Set frame rate, default=60', nargs='?', default=60)
parser.add_argument('-c', '--contain', help='Activate window borders, default=false', action='store_true')
args = parser.parse_args()

WIDTH = 1280
HEIGHT = 720

SCALE = 10
AGENT_SIZE = 2

agent_count = int(args.agents)
fps = int(args.fps)

random.seed()   # Uses current system time for seed

def create_agents(count):
    agents = []

    for i in range(count):
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        agents.append([pygame.Rect(WIDTH/2, HEIGHT/2, AGENT_SIZE, AGENT_SIZE), pygame.Color(r,g,b)])

    return agents

def get_rand_v():
    choice = random.randint(0,3)

    match choice:
        case 0: # Up
            return [0,-1]
        case 1: # Down
            return [0,1]
        case 2: # Left
            return [-1,0]
        case 3: # Right
            return [1,0]

def move_agent(window, agent):
    v = get_rand_v()
    for i in range(0, SCALE):
        if i == 0:
            test = agent[0]
            test = test.move(v[0]*SCALE, v[1]*SCALE)
            if args.contain and not test.colliderect(pygame.Rect(0, 0, WIDTH, HEIGHT)):
                break
        agent[0] = agent[0].move(v[0], v[1])
        pygame.draw.rect(window, agent[1], agent[0])


def random_forest():
    pygame.init()
    window = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN|pygame.SCALED)
    clock = pygame.time.Clock()

    agents = create_agents(agent_count)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or any(pygame.key.get_pressed()):
                running = False

        for i in range(len(agents)):
            move_agent(window, agents[i])

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()

random_forest()
