import pygame as py
from config import *



class Sim:
    def __init__(self):
        self.system = []
    def add_obj(self, obj):
        self.system.append(obj)
    def draw(self, screen):
        for element in self.system:
            element.draw(screen)
    def movement(self, dt):
        for elem in self.system:
            elem.move(dt)
    def interaction(self, dt):
        for i, o1 in enumerate(self.system):
            total_force = py.Vector2((0,0))
            for j, o2 in enumerate(self.system):
                if (i==j):
                    continue
                vecteur = o1.pos - o2.pos
                dist = vecteur.length()
                if (dist >0):
                    vecteur = vecteur.normalize()
                    norme_force = G*o1.mass*o2.mass/(dist**2)
                    total_force += norme_force*(-vecteur)
            o1.acc = total_force /o1.mass
            o1.vel += o1.acc *dt
    def update(self, dt, substeps=10):
        sub_dt = dt / substeps
        for _ in range(substeps):
            self.interaction(sub_dt)
            self.movement(sub_dt)
class Planet:
    def __init__(self, color: tuple, mass: int, radius: int, pos: py.Vector2, vel: py.Vector2):
        self.color = color 
        self.mass = mass
        self.radius = radius
        self.pos = py.Vector2(pos)
        self.vel = py.Vector2(vel)
        self.acc = py.Vector2((0,0))
    
    def draw(self, screen):
        py.draw.circle(screen, self.color, self.pos, self.radius)
    def move(self, dt):
        self.pos += self.vel *dt
    

#start config
simulation = Sim()
sun = Planet(YELLOW,m_SUN, SUN_RAD, (sunx, HEIGHT//2), (0,0))
earth = Planet(BLUE,m_EARTH, EARTH_RAD, (earthx, HEIGHT//2), (0,earth_speed))
moon = Planet(GREY, m_MOON, MOON_RAD,   (moonx, HEIGHT//2),(0, moon_speed))
simulation.add_obj(sun)
simulation.add_obj(earth)
simulation.add_obj(moon)


def main():
    py.init()

    clock = py.time.Clock()
    screen = py.display.set_mode((WIDTH, HEIGHT))
    running = True
    global time_scale 
    while running:
        dt = clock.tick(FPS) /1000
        for e in py.event.get():
            if e.type == py.QUIT:
                running = False
            elif e.type == py.KEYDOWN:
                if e.key == py.K_DOWN:
                    time_scale *= 0.66
                elif e.key == py.K_UP:
                    time_scale *= 1.5
                elif e.key == py.K_SPACE:
                    time_scale = 0.0 if time_scale>0 else 1.0
        sim_dt = dt *time_scale
        if (sim_dt >0):
            dynamic_substeps = max(10, int(10*time_scale))
            simulation.update(sim_dt, substeps=dynamic_substeps)
        
        screen.fill((0,0,0))
        simulation.draw(screen)
        py.display.flip()
    
    py.quit()

main()