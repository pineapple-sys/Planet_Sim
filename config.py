import math

#Screen
WIDTH, HEIGHT = 600, 600
FPS = 60
#color
BLUE = (0,0,255)
GREY = (128, 128, 128)
YELLOW = (255, 255, 0)

#Constant
time_scale = 2.0
G = 30000

#sun
m_SUN = 75
SUN_RAD = 40
sunx = 0.5*WIDTH
#earth
earthx = 0.85*WIDTH
m_EARTH = 5
EARTH_RAD = 12
earth_speed= math.sqrt(G*m_SUN/(earthx-sunx))

#moon
m_MOON = 0.1
moonx = 0.9*WIDTH
moon_speed = earth_speed + math.sqrt(G*m_EARTH/(moonx-earthx))

MOON_RAD = EARTH_RAD/3
